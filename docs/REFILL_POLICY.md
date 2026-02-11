# Refill Scheduling Policy

## Window

Reminders fire `reminders_before_days` days ahead of the day-supply end so
the patient never runs out over a weekend.

## Adherence

Adherence = refills completed / refills expected in the period, clamped to
100 percent. Below 60 percent flags the patient for a pharmacist call.

## Schedule horizon

The upcoming schedule merges all active plans for the next 8 weeks, sorted
chronologically with per-medicine rows.
