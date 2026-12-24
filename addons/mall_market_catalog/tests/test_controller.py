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

    def test_API_03_public_search_hides_exact_stock_and_reports_availability(self):
        result = self.make_jsonrpc_request("/mall-market/search", {"query": "lip"})
        self.assertEqual(len(result), 1)
        self.assertNotIn("stock", result[0])
        self.assertTrue(result[0]["available"])

    def test_API_03_public_search_filters_and_limits_in_database(self):
        shop = self.env.ref("mall_market_core.shop_cosmetics")
        product = self.env["mall.market.product"].create(
            {"name": "Limit Test Product", "code": "LIM-001"}
        )
        self.env["mall.market.shop.offer"].create(
            [
                {
                    "shop_id": shop.id,
                    "product_id": product.id,
                    "price": 100000,
                    "stock": 1,
                    "visible": True,
                }
                for _ in range(55)
            ]
        )
        result = self.make_jsonrpc_request("/mall-market/search", {"query": "lim-001"})
        self.assertEqual(len(result), 50)
        self.assertTrue(
            all(
                o["product_name"] == "Limit Test Product"
                and "stock" not in o
                and o["available"]
                for o in result
            )
        )
        self.assertEqual(
            self.make_jsonrpc_request("/mall-market/search", {"query": "LIM-00"}), []
        )

    def test_API_04_inactive_shop_page_and_offers_not_reachable_anonymously(self):
        hidden_shop = self.env["mall.market.shop"].create(
            {
                "name": "Hidden Test Shop",
                "mall_id": self.env.ref("mall_market_core.mall_demo").id,
                "active": False,
            }
        )
        hidden_product = self.env["mall.market.product"].create(
            {"name": "Hidden Serum", "code": "HID-001"}
        )
        self.env["mall.market.shop.offer"].create(
            {
                "shop_id": hidden_shop.id,
                "product_id": hidden_product.id,
                "price": 100000,
                "stock": 9,
                "visible": True,
            }
        )
        response = self.url_open(f"/mall-market/shop/{hidden_shop.id}")
        self.assertEqual(response.status_code, 404)
        self.assertNotIn("Hidden Test Shop", response.text)
        self.assertNotIn("Hidden Serum", response.text)
        self.assertEqual(
            self.make_jsonrpc_request("/mall-market/search", {"query": "hidden"}), []
        )
        self.assertEqual(
            self.make_jsonrpc_request("/mall-market/search", {"query": "HID-001"}), []
        )

    def test_API_04_missing_shop_page_returns_not_found(self):
        missing_id = (
            self.env["mall.market.shop"].search([], order="id desc", limit=1).id + 1000
        )
        response = self.url_open(f"/mall-market/shop/{missing_id}")
        self.assertEqual(response.status_code, 404)
