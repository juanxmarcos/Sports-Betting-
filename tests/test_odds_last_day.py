"""Owner fix 2026-11-30: on the last day of the month the reserve may be spent (the free allowance renews)."""
from datetime import datetime, timezone

from sbi.sources import odds_api as oa


def test_reserve_is_kept_except_on_the_last_day_of_the_month():
    mid = datetime(2026, 11, 29, 15, 0, tzinfo=timezone.utc)       # two days left
    last = datetime(2026, 11, 30, 23, 0, tzinfo=timezone.utc)      # evening, last day of November (New York)
    assert oa.budget(20, mid, slot="evening") == 0                 # 20 - 20 reserve = nothing
    assert oa.budget(20, last, slot="evening") == 20               # last day: the reserve may go
    assert oa.budget(20, last, slot="morning") == int(20 * oa.MORNING_SHARE)
    assert oa.budget(0, last, slot="evening") == 0
