"""Owner request 2026-11-30: the Doyen Score, one 0-10 rating per parlay (60% likelihood, 40% value).
Every game, price and probability here is test data."""
import re
from datetime import timedelta

from sbi import parlay_estimated as pe
from tests import test_parlay_history as ph
from tests.test_parlay_history import NOW, _card, _data, _rec, _run, needs_node


def test_score_formula_and_tiers():
    assert pe.doyen_score(0.62, 0.05, 2) == 10.0 and pe.doyen_score(0.30, -0.15, 2) == 0.0
    assert pe.doyen_score(0.50, 0.05, 3) == 10.0 and pe.doyen_score(0.18, -0.15, 3) == 0.0
    # 2026-12-01: a 45% three-leg parlay is judged as a three-leg parlay, not against a 2-leg bar
    assert pe.doyen_score(0.4518, -0.1286, 3) == 5.5        # 0.6 x 0.849 + 0.4 x 0.107
    assert pe.doyen_score(0.4518, -0.1286, 3) > pe.doyen_score(0.4518, -0.1286, 2)
    assert pe.doyen_score(0.5, 0.0) == pe.doyen_score(0.5, 0.0, 2)        # unknown size: the 2-leg range
    assert pe.doyen_score(0.9, 0.5) == 10.0 and pe.doyen_score(0.05, -0.5) == 0.0   # clamped
    assert pe.doyen_score(None, 0.1) is None and pe.doyen_score("", 0.1) is None
    assert [pe.score_label(x) for x in (9.2, 8.4, 7.0, 6.5, 5.5, 4)] == ["Elite", "Strong", "Good", "Fair", "Fair", "Risky"]
    assert pe.score_label(None) is None


def test_card_carries_the_score_from_its_own_numbers():
    from tests.test_parlay_estimated import _pool_leg
    legs = [_pool_leg(1, {"B": (1.5, 0.7)}), _pool_leg(2, {"B": (1.6, 0.66)})]
    c = pe.combo(legs)
    rec = pe.card(c, "2026-11-13")
    assert rec["doyen_score"] == pe.doyen_score(c["joint_prob"], c["estimated_ev"], 2)
    assert rec["doyen_label"] == pe.score_label(rec["doyen_score"])


@needs_node
def test_open_card_shows_the_ring_and_history_shows_the_number():
    later = [("A v B", "A to win", NOW + timedelta(hours=1)), ("C v D", "C to win", NOW + timedelta(hours=2))]
    r = dict(_rec("pe-open", legs=later), doyen_score=8.2, doyen_label="Strong")
    html = _run({"data": _data([r]), "now": ph._iso(NOW)})
    card = _card(html, "pe-open")
    assert 'class="dscore hi" data-doyen-score="8.2"' in card and ">8.2</text>" in card and ">Strong<" in card
    old = _run({"data": _data([dict(_rec("pe-o", legs=later), doyen_score=6.5, doyen_label="Strong")]), "now": ph._iso(NOW)})
    assert ">Fair<" in _card(old, "pe-o") and ">Strong<" not in _card(old, "pe-o")   # label follows the current tiers
    plain = _run({"data": _data([_rec("pe-x", legs=later)]), "now": ph._iso(NOW)})
    assert "dscore" not in _card(plain, "pe-x")                    # no score published: no ring
    hist = _run({"data": _data([], history=[dict(_rec("pe-h", result="lost"), doyen_score=3.1)]),
                 "now": ph._iso(NOW), "hash": "#/history"})
    assert re.search(r'class="spill low" data-doyen-score="3.1"[^>]*><i></i>Doyen Score <b>3.1</b> Risky', hist)


@needs_node
def test_history_table_shows_win_rate_by_score_label():   # owner request 2026-12-04
    def h(pid, res, sc):
        return dict(_rec(pid, result=res), doyen_score=sc)
    hist = [h("a", "won", 8.4), h("b", "lost", 8.1), h("c", "won", 8.9), h("d", "lost", 4.0),
            h("e", "open", 4.2), h("f", "won", 6.0), h("g", "lost", 6.2), h("x", "lost", None)]
    html = _run({"data": _data([], history=hist), "now": ph._iso(NOW), "hash": "#/history"})
    assert "data-ph-by-score" in html
    rows = dict(re.findall(r'data-score-tier="(\w+)">(.*?)</tr>', html))
    assert set(rows) == {"Strong", "Fair", "Risky"}                       # empty tiers are left out
    assert "<td>2–1</td><td><b>67%</b></td><td>8.5</td><td>0</td>" in rows["Strong"]
    assert "<td>1–1</td><td><b>50%</b></td><td>6.1</td><td>0</td>" in rows["Fair"]
    assert "<td>0–1</td><td><b>0%</b></td><td>4.1</td><td>1</td>" in rows["Risky"]
