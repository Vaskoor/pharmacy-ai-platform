from app.services.interactions import screen, check_pair
from app.services.refills import RefillPlan, next_refill_date, is_due, adherence_rate
from datetime import date


def test_detects_major_pair():
    hit = check_pair("warfarin", "Aspirin")
    assert hit is not None
    assert hit.severity == "major"


def test_screen_orders_worst_first():
    findings = screen(["Ibuprofen", "Warfarin", "sertraline", "Tramadol"])
    assert findings[0]["severity"] == "major"
    assert {tuple(f["drugs"]) for f in findings} >= {("ibuprofen", "warfarin"), ("sertraline", "tramadol")}


def test_clean_list_has_no_findings():
    assert screen(["paracetamol", "oral rehydration salts"]) == []


def test_refill_math():
    plan = RefillPlan(medicine="metformin", days_supply=30, started_on=date(2026, 5, 1), reminders_before_days=3)
    assert next_refill_date(plan).isoformat() == "2026-06-03"
    assert is_due(plan, date(2026, 6, 4))
    assert not is_due(plan, date(2026, 5, 20))
    assert adherence_rate(4, 2) == 50.0
