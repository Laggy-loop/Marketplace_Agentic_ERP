from odoo import fields, models
from .logic import sla_state

class SupportCase(models.Model):
    """Adapted from CRM lead + SLA tracking."""
    _name = "mall.market.support.case"
    _description = "Support case"
    name = fields.Char(required=True)
    kind = fields.Selection([("stock_out","Stock out"),("return","Return"),("complaint","Complaint"),("onboarding","Shop onboarding")], default="complaint")
    shop_id = fields.Many2one("mall.market.shop")
    order_id = fields.Many2one("mall.market.order")
    order_code = fields.Char(help="Support access is scoped to this order code")
    assignee_id = fields.Many2one("res.users")
    state = fields.Selection([("new","New"),("in_progress","In progress"),("waiting_shop","Waiting shop"),("done","Done"),("escalated","Escalated")], default="new")
    created_at = fields.Datetime(default=fields.Datetime.now)

    def sla(self):
        self.ensure_one()
        return sla_state(self.kind, self.created_at)

class ShopOnboarding(models.Model):
    """Adapted from contact verification: shop requests, mall approves."""
    _name = "mall.market.shop.onboarding"
    _description = "Shop onboarding request"
    shop_name = fields.Char(required=True)
    contact_name = fields.Char()
    contact_phone = fields.Char()
    verified = fields.Boolean(default=False)
    state = fields.Selection([("requested","Requested"),("verified","Verified"),("approved","Approved"),("rejected","Rejected")], default="requested")
    shop_id = fields.Many2one("mall.market.shop")
