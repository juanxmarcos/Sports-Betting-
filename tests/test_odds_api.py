from datetime import datetime, timedelta, timezone

import pytest

from sbi import config, db
from sbi.sources import odds_api as oa

EVENT = {"id": "x", "sport_key": "soccer_uefa_nations_league", "commence_time": "2026-11-14T17:00:00Z",
         "home_team": "Norway", "away_team": "Wales",
         "bookmakers": [
             {"key": "pinnacle", "title": "Pinnacle", "last_update": "2026-11-14T08:00:00Z",
              "markets": [{"key": "h2h", "outcomes": [{"name": "Norway", "price": 1.25}, {"name": "Wales", "price": 12.5},
                                                      {"name": "Draw", "price": 6.6}]},
                          {"key": "totals", "outcomes": [{"name": "Over", "price": 1.9, "point": 2.5},
                                                         {"name": "Under", "price": 1.98, "point": 2.5}]}]},
             {"key": "betfair_ex_eu", "title": "Betfair", "last_update": "2026-11-14T08:01:00Z",
              "markets": [{"key": "h2h", "outcomes": [{"name": "Norway", "price": 1.26}, {"name": "Wales", "price": 13.0},
                                                      {"name": "Draw", "price": 6.8}]},
                          {"key": "spreads", "outcomes": [{"name": "Norway", "price": 1.95, "point": -1.5},
                                                          {"name": "Wales", "price": 1.95, "point": 1.5}]}]}]}


def test_parse_odds():
    rows = oa.parse_odds(EVENT)
    d = {(b, m, s, l): p for b, m, s, l, p, _ in rows}
    assert d[("Pinnacle", "1X2", "H", None)] == 1.25
    assert d[("Pinnacle", "1X2", "D", None)] == 6.6
    assert d[("Pinnacle", "OU", "over", 2.5)] == 1.9
    assert d[("Betfair Exchange", "AH", "home", -1.5)] == 1.95
    assert d[("Betfair Exchange", "AH", "away", -1.5)] == 1.95  # home-perspective line


def test_name_similarity():
    assert oa.similarity("Manchester City", "Man City") >= 0.6
    assert oa.similarity("Bosnia & Herzegovina", "Bosnia and Herzegovina") == 1.0
    assert oa.similarity("Türkiye", "Turkiye") == 1.0
    assert oa.similarity("Norway", "Wales") < 0.6


def test_budget():
    now = datetime(2026, 11, 12, tzinfo=timezone.utc)  # 19 days left, one run a day (issue #53)
    assert oa.budget(None, now) == oa.UNKNOWN_REMAINING_CAP == 12   # unknown remaining: old per-run cap
    assert oa.budget(420, now) == 21                           # the single run spends the whole daily (420-20)/19
    assert oa.budget(420, now, spent_today=16) == 5            # (436-20)/19 = 21.9 - 16: a second run gets the rest
    assert oa.budget(10_000, now) == oa.MAX_CREDITS_PER_RUN    # hard per-run cap still applies
    assert oa.budget(100, now) == 4                            # (100-20)/19 = 4.2
    assert oa.budget(15, now) == 0


def test_no_key_skips(monkeypatch, tmp_path):
    monkeypatch.delenv("ODDS_API_KEY", raising=False)
    con = db.connect(tmp_path / "t.sqlite")
    assert oa.ingest(con, datetime.now(timezone.utc)) == {"skipped": "ODDS_API_KEY not set"}


def test_ingest_matches_and_stores(monkeypatch, tmp_path):
    con = db.connect(tmp_path / "t.sqlite")
    con.execute("""INSERT INTO events(event_id,sport,league,kickoff_utc,home,away,status,source,updated_at)
                   VALUES ('football:INT:uefa.nations:20261114:1','football','INT:uefa.nations',
                   '2026-11-14T17:00:00+00:00','Norway','Wales','scheduled','t','t')""")
    monkeypatch.setenv("ODDS_API_KEY", "dummy")
    calls = []

    def fake_get(path, params, api_key):
        calls.append(path)
        usage = {"remaining": "400", "used": "100", "last": "0"}
        if path == "/sports":
            return [{"key": "soccer_uefa_nations_league", "active": True}], usage
        if path.endswith("/events"):
            return [EVENT], usage
        return [EVENT], {**usage, "remaining": "398", "last": "2"}

    monkeypatch.setattr(oa, "_get", fake_get)
    now = datetime(2026, 11, 13, 12, tzinfo=timezone.utc)
    out = oa.ingest(con, now)
    assert out["matched"] == 1 and out["credits_spent"] == 2 and out["odds_rows"] > 5
    assert "/sports/soccer_uefa_nations_league/odds" in calls
    url = con.execute("SELECT source_url FROM odds LIMIT 1").fetchone()[0]
    assert "apiKey" not in url and "dummy" not in url


def test_parse_two_way():
    ev = {"home_team": "Detroit Lions", "away_team": "New England Patriots", "bookmakers": [
        {"key": "pinnacle", "title": "Pinnacle", "last_update": "2026-11-14T08:00:00Z", "markets": [
            {"key": "h2h", "outcomes": [{"name": "Detroit Lions", "price": 1.65}, {"name": "New England Patriots", "price": 2.35}]},
            {"key": "spreads", "outcomes": [{"name": "Detroit Lions", "price": 1.91, "point": -2.5},
                                            {"name": "New England Patriots", "price": 1.95, "point": 2.5}]},
            {"key": "totals", "outcomes": [{"name": "Over", "price": 1.9, "point": 51.5}, {"name": "Under", "price": 1.95, "point": 51.5}]}]}]}
    d = {(m, s, l): p for _, m, s, l, p, _ in oa.parse_odds(ev, two_way=True)}
    assert d[("ML", "home", None)] == 1.65
    assert d[("SPREAD", "home", -2.5)] == 1.91 and d[("SPREAD", "away", -2.5)] == 1.95
    assert d[("TOTAL", "over", 51.5)] == 1.9


def test_due_schedule(tmp_path):
    con = db.connect(tmp_path / "t.sqlite")
    now = datetime(2026, 11, 13, 12, tzinfo=timezone.utc)
    assert oa._due(con, "basketball_nba", now + timedelta(hours=8), now)       # never fetched
    con.execute("INSERT INTO odds_api_fetches VALUES ('basketball_nba', ?, 3)", ((now - timedelta(hours=2)).isoformat(),))
    assert not oa._due(con, "basketball_nba", now + timedelta(hours=8), now)   # fetched 2h ago, game in 8h
    assert oa._due(con, "basketball_nba", now + timedelta(hours=2), now)       # final pre-game refresh
    assert not oa._due(con, "basketball_nba", now + timedelta(hours=30), now)  # already looked today


def test_book_normalisation():
    from sbi.sources.books import normalize_book
    assert normalize_book("Bet 365") == normalize_book("Bet365") == "Bet365"
    assert normalize_book("DraftKings - Live Odds") == ""
    assert normalize_book("Unibet (SE)") == normalize_book("Unibet (UK)")


def test_ingest_keeps_whole_week(monkeypatch, tmp_path):
    """Regression: v0.3 dropped events beyond 36h from paid responses."""
    con = db.connect(tmp_path / "t.sqlite")
    now = datetime(2026, 11, 13, 12, tzinfo=timezone.utc)
    evs = []
    for k, d in enumerate((1, 3, 6, 9)):
        t = now + timedelta(days=d)
        con.execute("""INSERT INTO events(event_id,sport,league,kickoff_utc,home,away,status,source,updated_at)
                       VALUES (?,?,?,?,?,?,?,?,?)""", (f"nba:{k}", "nba", "NBA", t.isoformat(), f"H{k} Team", f"A{k} Team",
                                                     "scheduled", "t", "t"))
        evs.append({"home_team": f"H{k} Team", "away_team": f"A{k} Team", "commence_time": t.isoformat().replace("+00:00", "Z"),
                    "bookmakers": [{"key": "pinnacle", "title": "Pinnacle", "last_update": now.isoformat().replace("+00:00", "Z"),
                                    "markets": [{"key": "h2h", "outcomes": [{"name": f"H{k} Team", "price": 1.8},
                                                                            {"name": f"A{k} Team", "price": 2.1}]}]}]})
    monkeypatch.setenv("ODDS_API_KEY", "dummy")
    def fake_get(path, params, api_key):
        u = {"remaining": "400", "used": "100", "last": "0"}
        if path == "/sports":
            return [{"key": "basketball_nba", "active": True}], u
        return evs, u
    monkeypatch.setattr(oa, "_get", fake_get)
    out = oa.ingest(con, now)
    assert out["matched"] == 3                         # day 1, 3 and 6 kept; day 9 is outside the 7-day window
    assert out["coverage"]["basketball_nba"] == {"returned": 4, "in_window": 3, "matched": 3}


def test_errors_never_leak_api_key(monkeypatch, tmp_path):
    con = db.connect(tmp_path / "t.sqlite")
    monkeypatch.setenv("ODDS_API_KEY", "abcdef1234567890secret")
    assert "abcdef1234567890secret" not in db.redact("422 for url: https://x/odds?markets=h2h&apiKey=abcdef1234567890secret")
    assert "secret" not in db.redact("token abcdef1234567890secret leaked")

    class R:
        status_code, text = 422, "bad market"
    monkeypatch.setattr(oa.requests, "get", lambda *a, **k: R())
    with pytest.raises(RuntimeError) as ei:
        oa._get("/sports/x/odds", {}, "abcdef1234567890secret")
    assert "abcdef1234567890secret" not in str(ei.value)
    with pytest.raises(RuntimeError):
        with db.job(con, "t"):
            raise RuntimeError("https://api/odds?apiKey=abcdef1234567890secret")
    row = con.execute("SELECT details FROM job_runs").fetchone()[0]
    assert "abcdef1234567890secret" not in row and "REDACTED" in row


def test_one_failing_competition_does_not_stop_others(monkeypatch, tmp_path):
    con = db.connect(tmp_path / "t.sqlite")
    now = datetime(2026, 11, 13, 12, tzinfo=timezone.utc)
    t = now + timedelta(days=1)
    con.execute("""INSERT INTO events(event_id,sport,league,kickoff_utc,home,away,status,source,updated_at)
                   VALUES ('n1','nba','NBA',?,'H Team','A Team','scheduled','t','t')""", (t.isoformat(),))
    # the soccer competition also has a matching stored event, so its (failing) odds call is attempted
    con.execute("""INSERT INTO events(event_id,sport,league,kickoff_utc,home,away,status,source,updated_at)
                   VALUES ('s1','football','INT:uefa.nations',?,'H Team','A Team','scheduled','t','t')""", (t.isoformat(),))
    monkeypatch.setenv("ODDS_API_KEY", "dummy")
    ev = [{"home_team": "H Team", "away_team": "A Team", "commence_time": t.isoformat().replace("+00:00", "Z"),
           "bookmakers": [{"key": "pinnacle", "title": "Pinnacle", "last_update": now.isoformat().replace("+00:00", "Z"),
                           "markets": [{"key": "h2h", "outcomes": [{"name": "H Team", "price": 1.8}, {"name": "A Team", "price": 2.1}]}]}]}]
    def fake_get(path, params, api_key):
        u = {"remaining": "400", "used": "100", "last": "0"}
        if path == "/sports":
            return [{"key": "soccer_uefa_nations_league", "active": True}, {"key": "basketball_nba", "active": True}], u
        if path.endswith("/events"):
            return ev, u
        if "soccer" in path:
            raise RuntimeError("The Odds API HTTP 422 for /sports/soccer_uefa_nations_league/odds")
        return ev, u
    monkeypatch.setattr(oa, "_get", fake_get)
    out = oa.ingest(con, now)
    assert out["matched"] == 1 and out["errors"] and "basketball_nba" in out["fetched"]


# ---- issue #24: quota safeguards ------------------------------------------------------------

def _nba(con, now, n=1):
    """n stored NBA events tomorrow + the matching provider payload (Pinnacle h2h)."""
    t = now + timedelta(days=1)
    evs = []
    for k in range(n):
        con.execute("""INSERT INTO events(event_id,sport,league,kickoff_utc,home,away,status,source,updated_at)
                       VALUES (?,?,?,?,?,?,?,?,?)""", (f"nba:{k}", "nba", "NBA", t.isoformat(), f"H{k} Team", f"A{k} Team",
                                                     "scheduled", "t", "t"))
        evs.append({"home_team": f"H{k} Team", "away_team": f"A{k} Team", "commence_time": t.isoformat().replace("+00:00", "Z"),
                    "bookmakers": [{"key": "pinnacle", "title": "Pinnacle", "last_update": now.isoformat().replace("+00:00", "Z"),
                                    "markets": [{"key": "h2h", "outcomes": [{"name": f"H{k} Team", "price": 1.8},
                                                                            {"name": f"A{k} Team", "price": 2.1}]}]}]})
    return evs


def _fake(monkeypatch, sports, events, odds=None, last="0", calls=None):
    def fake_get(path, params, api_key):
        if calls is not None:
            calls.append((path, dict(params)))
        u = {"remaining": "400", "used": "100", "last": "0"}
        if path == "/sports":
            return [{"key": k, "active": True} for k in sports], u
        sk = path.split("/")[2]
        if path.endswith("/events"):
            return events.get(sk, []), u
        return (odds or events).get(sk, []), {**u, "last": last}
    monkeypatch.setenv("ODDS_API_KEY", "dummy")
    monkeypatch.setattr(oa, "_get", fake_get)


def test_request_cost_follows_the_documented_formula():
    assert oa.request_cost("h2h,totals") == 2                                   # today's club-soccer call
    assert oa.request_cost("h2h,spreads,totals") == 3                           # today's NFL/NBA call
    ten = tuple(f"b{i}" for i in range(10))
    assert oa.request_cost("h2h,totals", bookmakers=ten) == 2                   # 10 bookmakers = 1 region
    assert oa.request_cost("h2h,totals", bookmakers=ten + ("b10",)) == 4        # 11 would be billed as 2 regions
    assert oa.request_cost("h2h", bookmakers=("pinnacle",)) == 1


def test_bookmaker_selection_is_all_or_nothing(monkeypatch):
    monkeypatch.delenv(oa.BOOKMAKERS_ENV, raising=False)
    assert oa.bookmaker_selection() == ((), None)                               # default: unset, no list
    keys, why = oa.bookmaker_selection(" Pinnacle, betfair_ex_eu ,draftkings,pinnacle ")
    assert keys == ("pinnacle", "betfair_ex_eu", "draftkings") and why is None   # trimmed, lower-cased, de-duplicated
    eleven = ",".join(sorted(oa.KNOWN_BOOKMAKER_KEYS)[:11])
    assert oa.bookmaker_selection(eleven)[0] == () and "second region" in oa.bookmaker_selection(eleven)[1]
    for bad, word in (("pinnacle,polymarket", "not bookmaker odds"), ("pinnacle,kalshi", "not bookmaker odds"),
                      ("pinnacle,prizepicks", "not bookmaker odds"), ("pinnacle,williamhill_us", "paid plans only"),
                      ("pinnacle,pinacle", "unknown bookmaker key")):
        keys, why = oa.bookmaker_selection(bad)
        assert keys == () and word in why, bad
    assert not oa.KNOWN_BOOKMAKER_KEYS & (oa.NOT_BOOKMAKER_KEYS | oa.PAID_ONLY_KEYS)


def test_default_request_is_unchanged(monkeypatch, tmp_path):
    """Without the opt-in the paid call still asks for regions=eu and never sends `bookmakers`."""
    monkeypatch.delenv(oa.BOOKMAKERS_ENV, raising=False)
    con = db.connect(tmp_path / "t.sqlite")
    now = datetime(2026, 11, 13, 12, tzinfo=timezone.utc)
    evs, calls = _nba(con, now), []
    _fake(monkeypatch, ["basketball_nba"], {"basketball_nba": evs}, last="3", calls=calls)
    out = oa.ingest(con, now)
    params = [p for path, p in calls if path.endswith("/odds")][0]
    assert params["regions"] == "eu" and "bookmakers" not in params
    assert out["credits_spent"] == 3 and "bookmakers_requested" not in out and "cost_mismatch" not in out
    assert "regions=eu" in con.execute("SELECT source_url FROM odds LIMIT 1").fetchone()[0]


def test_opt_in_bookmaker_list_replaces_the_region_at_the_same_cost(monkeypatch, tmp_path):
    monkeypatch.setenv(oa.BOOKMAKERS_ENV, "pinnacle,betfair_ex_eu,draftkings,fanduel")
    con = db.connect(tmp_path / "t.sqlite")
    now = datetime(2026, 11, 13, 12, tzinfo=timezone.utc)
    evs, calls = _nba(con, now), []
    _fake(monkeypatch, ["basketball_nba"], {"basketball_nba": evs}, last="3", calls=calls)
    out = oa.ingest(con, now)
    params = [p for path, p in calls if path.endswith("/odds")][0]
    assert params["bookmakers"] == "pinnacle,betfair_ex_eu,draftkings,fanduel" and "regions" not in params
    assert out["credits_spent"] == 3 and out["bookmakers_requested"] == ["pinnacle", "betfair_ex_eu", "draftkings", "fanduel"]
    url = con.execute("SELECT source_url FROM odds LIMIT 1").fetchone()[0]
    assert "bookmakers=pinnacle,betfair_ex_eu,draftkings,fanduel" in url and "dummy" not in url


def test_invalid_bookmaker_list_falls_back_to_the_default_region(monkeypatch, tmp_path):
    monkeypatch.setenv(oa.BOOKMAKERS_ENV, "pinnacle,polymarket")
    con = db.connect(tmp_path / "t.sqlite")
    now = datetime(2026, 11, 13, 12, tzinfo=timezone.utc)
    evs, calls = _nba(con, now), []
    _fake(monkeypatch, ["basketball_nba"], {"basketball_nba": evs}, last="3", calls=calls)
    out = oa.ingest(con, now)
    params = [p for path, p in calls if path.endswith("/odds")][0]
    assert params["regions"] == "eu" and "bookmakers" not in params
    assert "polymarket" in out["bookmakers_ignored"] and out["matched"] == 1


def test_no_credit_is_spent_when_no_listed_event_matches(monkeypatch, tmp_path):
    """Measured in production: 32 of 95 credits bought responses in which nothing could be matched.
    The free event list is checked first; such a competition is skipped and named."""
    con = db.connect(tmp_path / "t.sqlite")
    now = datetime(2026, 11, 13, 12, tzinfo=timezone.utc)
    nba, calls = _nba(con, now), []
    t = (now + timedelta(days=2)).isoformat().replace("+00:00", "Z")
    epl = [{"home_team": "Arsenal", "away_team": "Chelsea", "commence_time": t, "bookmakers": []}]   # not stored by us
    _fake(monkeypatch, ["basketball_nba", "soccer_epl"], {"basketball_nba": nba, "soccer_epl": epl}, last="3", calls=calls)
    out = oa.ingest(con, now)
    paid = [path for path, _ in calls if path.endswith("/odds")]
    assert paid == ["/sports/basketball_nba/odds"]
    assert out["skipped_no_matching_event"] == ["soccer_epl"] and out["credits_spent"] == 3
    assert con.execute("SELECT COUNT(*) FROM odds_api_fetches WHERE sport_key='soccer_epl'").fetchone()[0] == 0


def test_tennis_pre_check_accepts_swapped_player_order(monkeypatch, tmp_path):
    con = db.connect(tmp_path / "t.sqlite")
    now = datetime(2026, 11, 13, 12, tzinfo=timezone.utc)
    t = now + timedelta(days=1)
    con.execute("""INSERT INTO events(event_id,sport,league,kickoff_utc,home,away,status,source,updated_at)
                   VALUES ('t1','tennis','TENNIS:ATP',?,'Jannik Sinner','Carlos Alcaraz','scheduled','t','t')""", (t.isoformat(),))
    ev = [{"home_team": "Carlos Alcaraz", "away_team": "Jannik Sinner", "commence_time": t.isoformat().replace("+00:00", "Z"),
           "bookmakers": [{"key": "pinnacle", "title": "Pinnacle", "last_update": now.isoformat().replace("+00:00", "Z"),
                           "markets": [{"key": "h2h", "outcomes": [{"name": "Carlos Alcaraz", "price": 1.8},
                                                                   {"name": "Jannik Sinner", "price": 2.1}]}]}]}]
    _fake(monkeypatch, ["tennis_atp_finals"], {"tennis_atp_finals": ev}, last="1")
    out = oa.ingest(con, now)
    assert out["fetched"] == ["tennis_atp_finals"] and out["matched"] == 1 and not out["skipped_no_matching_event"]
    assert con.execute("SELECT price FROM odds WHERE selection='home'").fetchone()[0] == 2.1     # Sinner is our home


def test_overcharge_stops_further_spending(monkeypatch, tmp_path):
    """If the provider reports a higher cost than the documented formula, keep what was bought and stop."""
    con = db.connect(tmp_path / "t.sqlite")
    now = datetime(2026, 11, 13, 12, tzinfo=timezone.utc)
    nba, calls = _nba(con, now), []
    t = now + timedelta(days=1)
    con.execute("""INSERT INTO events(event_id,sport,league,kickoff_utc,home,away,status,source,updated_at)
                   VALUES ('f1','nfl','NFL',?,'H0 Team','A0 Team','scheduled','t','t')""", (t.isoformat(),))
    _fake(monkeypatch, ["americanfootball_nfl", "basketball_nba"], {"americanfootball_nfl": nba, "basketball_nba": nba},
          last="6", calls=calls)                       # expected 3, charged 6
    out = oa.ingest(con, now)
    assert len([1 for path, _ in calls if path.endswith("/odds")]) == 1
    assert out["cost_mismatch"]["expected"] == 3 and out["cost_mismatch"]["charged"] == 6
    assert out["credits_spent"] == 6 and out["matched"] == 1          # the paid response is still stored
    assert con.execute("SELECT credits FROM odds_api_fetches").fetchone()[0] == 6


def test_prediction_market_keys_are_never_stored_as_bookmakers():
    ev = {"home_team": "H Team", "away_team": "A Team", "bookmakers": [
        {"key": k, "title": title, "markets": [{"key": "h2h", "last_update": "2026-11-14T08:00:00Z",
                                                "outcomes": [{"name": "H Team", "price": 1.8}, {"name": "A Team", "price": 2.1}]}]}
        for k, title in (("pinnacle", "Pinnacle"), ("polymarket", "Polymarket"), ("kalshi", "Kalshi"), ("prizepicks", "PrizePicks"))]}
    assert {r[0] for r in oa.parse_odds(ev, two_way=True)} == {"Pinnacle"}


# ---------- issue #51: today's games (New York day) are refreshed first, inside the same budget ----------
def _epl_today(con, now, hours=5):
    t = now + timedelta(hours=hours)
    con.execute("""INSERT INTO events(event_id,sport,league,kickoff_utc,home,away,status,source,updated_at)
                   VALUES ('e1','football','E0',?,'Arsenal','Chelsea','scheduled','t','t')""", (t.isoformat(),))
    return [{"home_team": "Arsenal", "away_team": "Chelsea", "commence_time": t.isoformat().replace("+00:00", "Z"),
             "bookmakers": [{"key": "pinnacle", "title": "Pinnacle", "last_update": now.isoformat().replace("+00:00", "Z"),
                             "markets": [{"key": "h2h", "outcomes": [{"name": "Arsenal", "price": 2.1},
                                                                     {"name": "Chelsea", "price": 3.4},
                                                                     {"name": "Draw", "price": 3.5}]}]}]}]


def test_later_today_uses_the_new_york_day():
    now = datetime(2026, 11, 13, 12, tzinfo=timezone.utc)                       # 07:00 in New York
    assert oa.later_today(datetime(2026, 11, 14, 4, 30, tzinfo=timezone.utc), now)   # 23:30 NY, same day
    assert not oa.later_today(datetime(2026, 11, 14, 5, 30, tzinfo=timezone.utc), now)  # 00:30 NY, tomorrow
    assert not oa.later_today(now - timedelta(minutes=1), now)                   # already started


def test_plan_order_puts_todays_games_before_future_days():
    t0 = datetime(2026, 11, 13, 20, tzinfo=timezone.utc)
    items = [(False, 0, t0 + timedelta(hours=20), "basketball_nba", "NBA"),
             (True, 1, t0, "soccer_epl", "E0"),
             (False, 1, t0 + timedelta(hours=30), "soccer_spain_la_liga", "SP1"),
             (True, 0, t0 + timedelta(hours=2), "tennis_atp_finals", "TENNIS:ATP")]
    assert [p[2] for p in oa.plan_order(items)] == ["tennis_atp_finals", "soccer_epl", "basketball_nba",
                                                     "soccer_spain_la_liga"]


def test_ingest_spends_the_budget_on_todays_games_first(monkeypatch, tmp_path):
    con = db.connect(tmp_path / "t.sqlite")
    now = datetime(2026, 11, 13, 12, tzinfo=timezone.utc)
    nba, epl, calls = _nba(con, now), _epl_today(con, now), []                  # NBA tomorrow, EPL later today
    monkeypatch.setattr(oa, "MAX_CREDITS_PER_RUN", 3)                           # room for one competition only
    _fake(monkeypatch, ["basketball_nba", "soccer_epl"], {"basketball_nba": nba, "soccer_epl": epl}, calls=calls)
    out = oa.ingest(con, now)
    assert out["planned"] == ["soccer_epl", "basketball_nba"] and out["planned_today_first"] == ["soccer_epl"]
    assert [path for path, _ in calls if path.endswith("/odds")] == ["/sports/soccer_epl/odds"]
    assert out["credits_spent"] == 1 <= out["budget_credits"] == 3      # soccer h2h only: 1 credit (2026-12-01)
    assert out["today"] == {"events_in_responses": 1, "events_priced": 1}


@pytest.mark.parametrize("cap", [0, 1, 2, 3, 4, 5, 12])
def test_today_first_never_spends_more_than_the_budget(monkeypatch, tmp_path, cap):
    con = db.connect(tmp_path / "t.sqlite")
    now = datetime(2026, 11, 13, 12, tzinfo=timezone.utc)
    nba, epl = _nba(con, now), _epl_today(con, now)
    monkeypatch.setattr(oa, "MAX_CREDITS_PER_RUN", cap)
    _fake(monkeypatch, ["basketball_nba", "soccer_epl", "americanfootball_nfl"],
          {"basketball_nba": nba, "soccer_epl": epl, "americanfootball_nfl": nba})
    out = oa.ingest(con, now)
    assert out["credits_spent"] <= out["budget_credits"] <= cap
    assert sum(r[0] for r in con.execute("SELECT credits FROM odds_api_fetches")) == out["credits_spent"]
