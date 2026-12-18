from odoo import fields, models
from odoo.exceptions import UserError
from .logic import settlement_split

class Settlement(models.Model):
    """Next-morning shop settlement minus ~3% mall service fee."""
    _name = "mall.market.settlement"
    _description = "Shop settlement"
    shop_id = fields.Many2one("mall.market.shop", required=True)
    order_id = fields.Many2one("mall.market.order", required=True)
    total = fields.Float(required=True)
    fee_rate = fields.Float(default=0.03)
    fee = fields.Float(compute="_compute_split")
    shop_amount = fields.Float(compute="_compute_split")
    state = fields.Selection([("pending", "Pending"), ("approved", "Approved"), ("paid", "Paid")], default="pending")

    def _compute_split(self):
        for rec in self:
            split = settlement_split(rec.total, rec.fee_rate)
            rec.fee = split["fee"]
            rec.shop_amount = split["shop_amount"]

    def action_approve(self):
        """Human approval guardrail before money moves."""
        for rec in self:
            if rec.state != "pending":
                raise UserError("Only pending settlements can be approved")
            rec.state = "approved"
