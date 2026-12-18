from odoo import fields, models
from odoo.exceptions import UserError
from .logic import allocate_line, requires_human_approval

class Order(models.Model):
    """Multi-shop basket; adapted from request + sourcing allocation."""
    _name = "mall.market.order"
    _description = "Multi-shop order"
    name = fields.Char(required=True, default="New")
    customer_name = fields.Char(required=True)
    state = fields.Selection([("basket", "Basket"), ("paid", "Paid"), ("approved", "Approved"), ("handed_over", "Handed to dispatch"), ("shipped", "Shipped"), ("cancelled", "Cancelled")], default="basket")
    line_ids = fields.One2many("mall.market.order.line", "order_id")
    total = fields.Float(compute="_compute_total")

    def _compute_total(self):
        for order in self:
            order.total = sum(line.subtotal for line in order.line_ids)

    def action_pay(self):
        for order in self:
            for line in order.line_ids:
                line.allocate()
            order.state = "paid"

    def action_approve(self):
        """Human approval guardrail before dispatch."""
        for order in self:
            if order.state != "paid":
                raise UserError("Only paid orders can be approved")
            order.state = "approved"

class OrderLine(models.Model):
    _name = "mall.market.order.line"
    _description = "Order line"
    order_id = fields.Many2one("mall.market.order", required=True)
    product_id = fields.Many2one("mall.market.product", required=True)
    quantity = fields.Integer(default=1)
    allocation_ids = fields.One2many("mall.market.allocation", "line_id")
    subtotal = fields.Float(compute="_compute_subtotal")

    def _compute_subtotal(self):
        for line in self:
            line.subtotal = sum(a.quantity * a.price for a in line.allocation_ids)

    def allocate(self):
        offers = self.env["mall.market.shop.offer"].search([("product_id", "=", self.product_id.id)])
        data = [{"id": o.id, "price": o.discount_price or o.price, "stock": o.stock, "prep_hours": o.prep_hours, "visible": o.visible} for o in offers]
        for offer, qty in allocate_line(self.quantity, data):
            self.env["mall.market.allocation"].create({"line_id": self.id, "offer_id": offer["id"], "quantity": qty, "price": offer["price"]})

class Allocation(models.Model):
    _name = "mall.market.allocation"
    _description = "Allocation of a line to a shop offer"
    line_id = fields.Many2one("mall.market.order.line", required=True)
    offer_id = fields.Many2one("mall.market.shop.offer", required=True)
    quantity = fields.Integer(required=True)
    price = fields.Float(required=True)
