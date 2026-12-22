from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, new_test_user, tagged


@tagged("post_install", "-at_install")
class TestMallMarketCrmAccess(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.support_a = new_test_user(
            cls.env,
            login="mm_crm_support_a",
            groups="base.group_user,mall_market_core.group_support",
        )
        cls.support_b = new_test_user(
            cls.env,
            login="mm_crm_support_b",
            groups="base.group_user,mall_market_core.group_support",
        )
        cls.operator = new_test_user(
            cls.env,
            login="mm_crm_operator",
            groups="base.group_user,mall_market_core.group_operator",
        )
        cls.case_a, cls.case_b = cls.env["mall.market.support.case"].create(
            [
                {"name": "Access Test Case A", "assignee_id": cls.support_a.id},
                {"name": "Access Test Case B", "assignee_id": cls.support_b.id},
            ]
        )

    def test_ACC_01_support_sees_only_assigned_cases(self):
        visible = (
            self.env["mall.market.support.case"].with_user(self.support_a).search([])
        )
        self.assertEqual(visible.ids, [self.case_a.id])
        self.assertEqual(
            self.case_a.with_user(self.support_a).read(["name"])[0]["name"],
            "Access Test Case A",
        )
        with self.assertRaises(AccessError):
            self.case_b.with_user(self.support_a).read(["name"])

    def test_ACC_01_support_writes_assigned_case_but_cannot_create_or_unlink(self):
        own = self.case_a.with_user(self.support_a)
        own.write({"state": "in_progress"})
        self.assertEqual(own.state, "in_progress")
        with self.assertRaises(AccessError):
            own.unlink()
        with self.assertRaises(AccessError):
            self.case_b.with_user(self.support_a).write({"state": "in_progress"})
        with self.assertRaises(AccessError):
            self.env["mall.market.support.case"].with_user(self.support_a).create(
                {
                    "name": "Forbidden Case",
                }
            )
        self.assertTrue(self.case_a.exists())

    def test_DM_07_operator_sees_all_cases_and_unassigned_support_sees_none(self):
        visible = (
            self.env["mall.market.support.case"]
            .with_user(self.operator)
            .search(
                [
                    ("id", "in", [self.case_a.id, self.case_b.id]),
                ]
            )
        )
        self.assertEqual(set(visible.ids), {self.case_a.id, self.case_b.id})
        unassigned = new_test_user(
            self.env,
            login="mm_crm_support_none",
            groups="base.group_user,mall_market_core.group_support",
        )
        self.assertFalse(
            self.env["mall.market.support.case"].with_user(unassigned).search([])
        )
