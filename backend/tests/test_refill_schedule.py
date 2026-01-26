from datetime import date

from app.services.refills import RefillPlan, next_refill_date, upcoming_schedule


def test_next_refill_with_reminder_window():
    plan = RefillPlan(medicine="losartan", days_supply=28, started_on=date(2026, 1, 5), reminders_before_days=3)
    assert next_refill_date(plan).isoformat() == "2026-02-05"


def test_upcoming_schedule_is_sorted():
    plans = [
        RefillPlan(medicine="a", days_supply=30, started_on=date(2026, 1, 1)),
        RefillPlan(medicine="b", days_supply=10, started_on=date(2026, 1, 20)),
    ]
    rows = upcoming_schedule(plans, date(2026, 2, 1), weeks=6)
    dates = [r["date"] for r in rows]
    assert dates == sorted(dates)
