"""Settlement logic adapted from the original ERP settlement code."""

def settlement_split(total, fee_rate=0.03):
    """Mall deducts ~3% service fee; shop receives the rest next morning."""
    fee = round(total * fee_rate)
    return {"total": total, "fee": fee, "shop_amount": total - fee}

def cancellation_penalty(commission, hours_since_order):
    """Tiered penalty adapted from marketplace cancellation policy."""
    if hours_since_order <= 2:
        multiplier = 1
    elif hours_since_order <= 24:
        multiplier = 2
    else:
        multiplier = 3
    return commission * multiplier
