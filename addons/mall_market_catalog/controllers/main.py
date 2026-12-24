"""Public catalog controllers adapted from public catalog code.

Customers arrive from a shop page link (e.g. Instagram bio), search by
product name or code, and see complementary offers from other shops.
"""
try:
    from odoo import http
    from odoo.http import request
except ImportError:  # pure-logic tests without Odoo
    http = None

PUBLIC_SEARCH_LIMIT = 50

def search_offers(offers, query):
    """Pure helper kept for non-Odoo tests; the HTTP route filters in SQL."""
    q = (query or "").strip().lower()
    visible = [o for o in offers if o.get("visible", True) and o.get("stock", 0) > 0]
    if not q:
        return visible
    return [o for o in visible if q in o.get("product_name","").lower() or q == o.get("product_code","").lower()]

def shop_page_offers(offers, shop_id):
    return [o for o in offers if o.get("shop_id") == shop_id and o.get("visible", True)]

if http:
    class MallMarketCatalog(http.Controller):
        @http.route("/mall-market/shop/<int:shop_id>", type="http", auth="public", website=True)
        def shop_page(self, shop_id, **kw):
            shop = request.env["mall.market.shop"].sudo().search(
                [("id", "=", shop_id), ("active", "=", True)], limit=1)
            if not shop:
                raise request.not_found()
            offers = request.env["mall.market.shop.offer"].sudo().search(
                [("shop_id", "=", shop.id), ("visible", "=", True), ("stock", ">", 0)])
            return request.render("mall_market_catalog.shop_page",
                                  {"shop": shop, "offers": offers})

        @http.route("/mall-market/search", type="jsonrpc", auth="public")
        def search(self, query="", **kw):
            q = (query or "").strip()
            domain = [
                ("visible", "=", True),
                ("stock", ">", 0),
                ("shop_id.active", "=", True),
            ]
            if q:
                domain += ["|", ("product_id.name", "ilike", q), ("product_id.code", "=ilike", q)]
            offers = request.env["mall.market.shop.offer"].sudo().search(
                domain, limit=PUBLIC_SEARCH_LIMIT)
            return [{"id": o.id, "product_name": o.product_id.name,
                     "product_code": o.product_id.code or "", "price": o.price,
                     "available": o.stock > 0, "shop_id": o.shop_id.id,
                     "visible": o.visible} for o in offers]
