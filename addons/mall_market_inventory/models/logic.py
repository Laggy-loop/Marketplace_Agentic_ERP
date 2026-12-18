"""Inventory logic adapted from locations / picking / move-line code.

Shops keep live stock, confirm it daily, and stock is reserved at payment
so an in-store sale cannot also be sold online. Dispatch consolidates
handovers from several shops into one shipment.
"""
from datetime import date, timedelta

def is_stock_fresh(confirmed_date, today=None):
    """Daily confirmation rule: confirmation must be from today."""
    today = today or date.today()
    return confirmed_date == today

def reserve(stock, quantity):
    """Reserve quantity from available stock; return (reserved, remaining)."""
    if quantity <= 0:
        raise ValueError("quantity must be positive")
    if quantity > stock:
        raise ValueError("insufficient stock to reserve")
    return quantity, stock - quantity

def release(reserved, quantity):
    if quantity > reserved:
        raise ValueError("cannot release more than reserved")
    return reserved - quantity

def available(stock, reserved):
    return max(stock - reserved, 0)

def low_stock_offers(offers, threshold=2):
    return [o for o in offers if available(o.get("stock",0), o.get("reserved",0)) <= threshold]

def consolidation_plan(handovers):
    """Group shop handovers for one order into a single dispatch package."""
    ready=[h for h in handovers if h.get("state") in ("received","packed")]
    waiting=[h for h in handovers if h.get("state")=="waiting"]
    return {"ready_shops":[h["shop_id"] for h in ready],
            "waiting_shops":[h["shop_id"] for h in waiting],
            "can_ship": bool(ready) and not waiting,
            "package_count": 1 if ready else 0}

def picking_sequence(lines):
    """Pick by shop then product code so dispatch walks the mall once."""
    return sorted(lines, key=lambda l:(l.get("shop_id",0), l.get("product_code","")))
