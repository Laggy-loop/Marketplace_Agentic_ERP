"""CRM / SLA / exception logic adapted from RFQ SLA and exception code.

The mall processing centre follows up orders, returns and stock-outs.
Support sees only the shop page or order code assigned to them.
"""
from datetime import datetime, timedelta

SLA_HOURS = {"stock_out": 4, "return": 48, "complaint": 24, "onboarding": 72}

def sla_deadline(kind, created_at):
    return created_at + timedelta(hours=SLA_HOURS.get(kind, 24))

def sla_state(kind, created_at, now=None):
    now = now or datetime.now()
    deadline = sla_deadline(kind, created_at)
    if now > deadline:
        return "breached"
    if deadline - now <= timedelta(hours=2):
        return "at_risk"
    return "on_track"

def cancellation_rate(cancelled, total):
    if total <= 0:
        return 0.0
    return cancelled / total

def shop_health(cancelled, total, late, returns):
    """Marketplace-style performance tiers; no paid visibility."""
    rate = cancellation_rate(cancelled, total)
    if rate > 0.025 or late > 0.03:
        return "at_risk"
    if rate <= 0.01 and late <= 0.01 and returns <= 0.01:
        return "good"
    return "average"

def exception_escalation(kind, hours_open, amount=0):
    """Human approval guardrail for exceptions, adapted from exception auth."""
    if kind == "refund" and amount > 0:
        return "operator_approval"
    if hours_open > SLA_HOURS.get(kind, 24):
        return "lead"
    return "support"

def suggest_replacement_shop(offers, failed_shop_id):
    """When a shop cannot supply, suggest another shop with stock."""
    candidates=[o for o in offers if o.get("shop_id")!=failed_shop_id and o.get("stock",0)>0 and o.get("visible",True)]
    return sorted(candidates, key=lambda o:(o["price"], o.get("prep_hours",0)))[0] if candidates else None
