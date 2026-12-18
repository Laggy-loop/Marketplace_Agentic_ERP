"""Allocation logic adapted from the original ERP sourcing/allocation code.

A basket line is allocated across shop offers ranked by price, available
stock and preparation time. No paid visibility: ranking never uses fees.
"""

def rank_offers(offers):
    return sorted(offers, key=lambda o: (o["price"], o.get("prep_hours", 0), -o.get("stock", 0)))

def allocate_line(quantity, offers):
    """Return [(offer, qty)] covering quantity, or raise ValueError."""
    remaining = quantity
    result = []
    for offer in rank_offers([o for o in offers if o.get("stock", 0) > 0 and o.get("visible", True)]):
        if remaining <= 0:
            break
        take = min(remaining, offer["stock"])
        result.append((offer, take))
        remaining -= take
    if remaining > 0:
        raise ValueError("insufficient stock across shops")
    return result

def requires_human_approval(order_total, threshold=0):
    """Guardrail adapted from financial gate / advance approval logic."""
    return order_total > threshold
