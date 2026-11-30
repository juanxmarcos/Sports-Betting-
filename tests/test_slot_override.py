"""Owner 2026-11-30: a manual run may count as the evening run early (SBI_SLOT)."""
from datetime import datetime, timezone

from sbi import run_marker
from sbi.sources import odds_api as oa

MORNING = datetime(2026, 11, 30, 15, 40, tzinfo=timezone.utc)      # 10:40 AM New York


def test_slot_follows_new_york_time_by_default(monkeypatch):
    monkeypatch.delenv("SBI_SLOT", raising=False)
    assert run_marker.slot(MORNING) == oa.run_slot(MORNING) == "morning"


def test_manual_run_can_count_as_the_evening_run(monkeypatch):
    monkeypatch.setenv("SBI_SLOT", "evening")
    assert run_marker.slot(MORNING) == oa.run_slot(MORNING) == "evening"
    # the evening run may spend what is left of the day's allowance, not just the morning half
    assert oa.budget(10, MORNING, spent_today=10) == 10
    monkeypatch.setenv("SBI_SLOT", "nonsense")
    assert run_marker.slot(MORNING) == "morning"


def test_workflow_offers_the_choice_on_manual_runs():
    from pathlib import Path
    wf = (Path(__file__).resolve().parent.parent / ".github" / "workflows" / "daily.yml").read_text()
    assert "options: [auto, morning, evening]" in wf and "SBI_SLOT:" in wf
