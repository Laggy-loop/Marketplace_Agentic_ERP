from odoo.tests import HttpCase, tagged


@tagged("post_install", "-at_install")
class TestMallMarketCatalogController(HttpCase):
    def test_ENV_01_catalog_jsonrpc_search_returns_matching_offer(self):
        result = self.make_jsonrpc_request("/mall-market/search", {"query": "lip"})
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["product_name"], "Lipstick")

    def test_ENV_01_catalog_jsonrpc_search_returns_empty_for_no_match(self):
        result = self.make_jsonrpc_request(
            "/mall-market/search", {"query": "no-such-product"}
        )
        self.assertEqual(result, [])

    def test_ENV_01_catalog_shop_page_renders_offer(self):
        shop = self.env.ref("mall_market_core.shop_cosmetics")
        response = self.url_open(f"/mall-market/shop/{shop.id}")
        self.assertEqual(response.status_code, 200)
        self.assertIn("Moon Cosmetics", response.text)
        self.assertIn("Lipstick", response.text)
