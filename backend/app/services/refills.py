# Refill scheduling: adherence-aware reminders with day-supply math.

from dataclasses import dataclass
from datetime import date, timedelta


@dataclass
class RefillPlan:
    medicine: str
    days_supply: int
    started_on: date
    reminders_before_days: int = 3


def next_refill_date(plan: RefillPlan, refills_used=0):
    cycle = plan.days_supply + plan.reminders_before_days
    return plan.started_on + timedelta(days=cycle * (refills_used + 1))


def is_due(plan: RefillPlan, today: date, refills_used=0):
    return today >= next_refill_date(plan, refills_used)


def adherence_rate(expected_refills, refills_used):
    if expected_refills <= 0:
        return 0.0
    return round(min(1.0, refills_used / expected_refills) * 100, 1)


def upcoming_schedule(plans, today, weeks=8):
    out = []
    horizon = today + timedelta(days=weeks * 7)
    for plan in plans:
        d = next_refill_date(plan)
        while d <= horizon:
            out.append({"date": d.isoformat(), "medicine": plan.medicine})
            d += timedelta(days=plan.days_supply + plan.reminders_before_days)
    out.sort(key=lambda x: x["date"])
    return out
