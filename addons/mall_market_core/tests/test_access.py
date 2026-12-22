from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestMallMarketCoreAccess(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.mall = cls.env["mall.market.mall"].create({"name": "Access Test Mall"})
        cls.shop_a, cls.shop_b = cls.env["mall.market.shop"].create(
            [
                {"name": "Access Test Shop A", "mall_id": cls.mall.id},
                {"name": "Access Test Shop B", "mall_id": cls.mall.id},
            ]
        )
        cls.shop_a_user = new_test_user(
            cls.env,
            login="mm_core_shop_a",
            groups="base.group_user,mall_market_core.group_shop",
        )
        cls.shop_a_user.write({"shop_ids": [(6, 0, cls.shop_a.ids)]})
        cls.shop_b_user = new_test_user(
            cls.env,
            login="mm_core_shop_b",
            groups="base.group_user,mall_market_core.group_shop",
        )
        cls.shop_b_user.write({"shop_ids": [(6, 0, cls.shop_b.ids)]})
        cls.operator = new_test_user(
            cls.env,
            login="mm_core_operator",
            groups="base.group_user,mall_market_core.group_operator",
        )
        cls.no_group_user = new_test_user(
            cls.env,
            login="mm_core_no_group",
            groups="base.group_user",
        )

    def test_DM_07_shop_user_sees_only_own_shop(self):
        visible_a = self.env["mall.market.shop"].with_user(self.shop_a_user).search([])
        visible_b = self.env["mall.market.shop"].with_user(self.shop_b_user).search([])
        self.assertEqual(visible_a.ids, [self.shop_a.id])
        self.assertEqual(visible_b.ids, [self.shop_b.id])
        self.assertEqual(
            self.shop_a.with_user(self.shop_a_user).read(["name"])[0]["name"],
            "Access Test Shop A",
        )
        with self.assertRaises(AccessError):
            self.shop_b.with_user(self.shop_a_user).read(["name"])

    def test_DM_07_operator_sees_all_and_unassigned_user_has_no_access(self):
        visible = (
            self.env["mall.market.shop"]
            .with_user(self.operator)
            .search(
                [
                    ("id", "in", [self.shop_a.id, self.shop_b.id]),
                ]
            )
        )
        self.assertEqual(set(visible.ids), {self.shop_a.id, self.shop_b.id})
        no_access = self.env["mall.market.shop"].with_user(self.no_group_user)
        self.assertFalse(no_access.has_access("read"))
        with self.assertRaises(AccessError):
            no_access.search([])

    def test_ACC_01_shop_user_writes_own_but_cannot_unlink(self):
        own = self.shop_a.with_user(self.shop_a_user)
        own.write({"name": "Access Test Shop A Renamed"})
        self.assertEqual(own.name, "Access Test Shop A Renamed")
        with self.assertRaises(AccessError):
            own.unlink()
        self.assertTrue(self.shop_a.exists())
        with self.assertRaises(AccessError):
            self.shop_b.with_user(self.shop_a_user).write({"name": "Leaked"})
        self.assertEqual(self.shop_b.name, "Access Test Shop B")
