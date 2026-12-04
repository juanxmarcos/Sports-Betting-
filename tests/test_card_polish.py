"""Owner update 2026-12-04: smoother cards and day switching. Every game, price and probability here
is test data built for these tests, never a real recommendation."""
import re
from datetime import datetime, timedelta, timezone

from sbi import parlay_estimated as pe
from tests import test_parlay_history as ph
from tests.test_parlay_estimated import NOW, cards, ecard, eblock, render
from tests.test_parlay_previews import _previews
from tests.test_parlay_history import needs_node

ET_2330 = datetime(2026, 11, 14, 4, 30, tzinfo=timezone.utc)     # 11:30 PM New York, Fri Nov 13
ET_0015 = datetime(2026, 11, 14, 5, 15, tzinfo=timezone.utc)     # 12:15 AM New York, Sat Nov 14


def _at(r, *starts):
    for leg, t in zip(r["legs"], starts):
        leg["start_utc"] = t.isoformat()
    return r


# ---------- dates around midnight (New York) ----------
@needs_node
def test_a_late_night_game_belongs_to_today_and_an_after_midnight_game_to_tomorrow():
    late = _at(ecard("pe-late"), ET_2330, ET_2330 - timedelta(hours=1))
    after = _at(ecard("pe-after"), ET_0015, ET_2330)
    assert pe.card_problem(late, NOW) is None
    assert pe.card_problem(after, NOW) == "leg is not on today's date"
    html = render(eblock([late, after]))
    assert [c for _, c in cards(html)] == ["pe-late"] and re.search(r"11:30\sPM", html)
    # The same after-midnight game is a valid preview for Saturday, shown under Saturday's tab.
    pv = _at(ecard("pe-sat", date="2026-11-14", preview=True, preview_badge=pe.PREVIEW_BADGE),
             ET_0015, ET_0015 + timedelta(hours=12))
    assert pe.card_problem(pv, NOW, "2026-11-14", preview=True) is None
    sat = render(eblock([late], previews=_previews({"2026-11-14": [pv]})), hday="1")
    assert [c for _, c in cards(sat)] == ["pe-sat"] and "Saturday, November 14" in sat and "Saturday's top parlays</h1>" in sat
    assert re.search(r"12:15\sAM", sat)


# ---------- open -> started when the first game begins ----------
@needs_node
def test_recorded_parlay_flips_from_open_to_started_at_the_first_start():
    first = ph.NOW + timedelta(hours=2)
    rec = ph._rec("pe-x", legs=[("A v B", "A to win", first), ("C v D", "C to win", first + timedelta(hours=1))])
    def state(now):
        html = ph._run({"data": ph._data([rec]), "now": now.isoformat()})
        return re.search(r'data-parlay="pe-x"[^>]*data-state="(\w+)"', html).group(1), html
    s, html = state(first - timedelta(minutes=1))
    assert s == "open" and "Betting closed" not in ph._card(html, "pe-x")
    s, html = state(first)
    assert s == "closed" and "Started, betting closed" in ph._card(html, "pe-x")


# ---------- labels, note, verified quote, accessibility ----------
@needs_node
def test_estimated_label_one_note_and_no_fair_price_line():
    html = render(eblock([ecard("pe-1"), ecard("pe-2", prices=[2.0, 2.2])]))
    assert html.count('<div class="k">Estimated odds</div>') == 2 and "Typical odds" not in html
    assert html.count("data-odds-note") == 1 and html.rstrip().endswith('Sportsbook odds may differ.</p>')
    assert "paying more than it should" not in html and "Fair price" not in html
    assert "$39.90" in html                                                   # $10 x 3.99, stake included


@needs_node
def test_verified_quote_card_names_the_sportsbook_and_its_quoted_odds():
    from tests.test_parlay_cards import block, rec
    from tests.test_parlay_cards import render as render_cards
    html = render_cards(block([rec("p0", odds=6.5, mock=True)]))
    card = html[html.index("<article"):html.index("</article>")]
    assert re.search(r'<div class="k">[^<]+ quote</div><div class="v" data-quoted-odds>\+550 \(6\.50\)</div>', card)
    assert "Estimated odds" not in card and html.count("data-odds-note") == 1


@needs_node
def test_single_pick_stake_inputs_are_labelled_as_single_picks():
    from tests import test_singles_loose as sl
    html = sl._render(sl._block([sl._pick(1), sl._pick(2, hours=5)]))
    singles = html[html.index('id="singles"'):]
    labels = re.findall(r'aria-label="(Bet amount in dollars for [^"]+)"', singles)
    assert labels and all(l.startswith("Bet amount in dollars for single pick ") for l in labels)
    assert "for parlay" not in singles
    # stake inputs are real number inputs (keyboard reachable); day tabs are buttons
    assert 'type="number"' in singles
    assert re.search(r'<button class="[^"]*" data-f="hday" data-v="1" aria-pressed="false"', html)


@needs_node
def test_history_explains_why_record_and_trust_check_cover_different_samples():
    hist = [dict(ph._rec("a", day="2026-11-17", result="won")), dict(ph._rec("b", day="2026-11-25", result="lost")),
            dict(ph._rec("c", day="2026-11-26", result="won")), dict(ph._rec("d", day="2026-11-27", result="open"))]
    d = ph._data([], history=hist)
    d["estimated_parlays"]["trust"] = {"since": "2026-11-24", "settled": 2, "won": 1, "said": 0.4}
    html = ph._run({"data": d, "now": ph.NOW.isoformat(), "hash": "#/history"})
    note = re.search(r"data-samples>(.*?)</p>", html).group(1)
    assert "all 3 settled parlays since Nov 17" in note and "only the 2 settled since Nov 24" in note
