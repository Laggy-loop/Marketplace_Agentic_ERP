"""Catalog visibility logic adapted from public catalog code."""

def visible_offers(offers):
    return [o for o in offers if o.get("visible") and o.get("stock", 0) > 0 and o.get("shop_active", True)]

def complementary(offers, basket_categories, limit=4):
    """Recommend complementary categories; no paid placement."""
    return [o for o in visible_offers(offers) if o.get("category") not in basket_categories][:limit]
