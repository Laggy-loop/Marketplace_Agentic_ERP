from odoo import fields, models

class Handover(models.Model):
    """Shop hands goods to mall dispatch; adapted from fulfillment code."""
    _name = "mall.market.handover"
    _description = "Shop to dispatch handover"
    order_id = fields.Many2one("mall.market.order", required=True)
    shop_id = fields.Many2one("mall.market.shop", required=True)
    state = fields.Selection([("waiting", "Waiting"), ("received", "Received by dispatch"), ("packed", "Packed")], default="waiting")

class Shipment(models.Model):
    """One consolidated shipment for the whole basket."""
    _name = "mall.market.shipment"
    _description = "Consolidated shipment"
    order_id = fields.Many2one("mall.market.order", required=True)
    tracking_code = fields.Char()
    state = fields.Selection([("preparing", "Preparing"), ("shipped", "Shipped"), ("delivered", "Delivered"), ("returned", "Returned")], default="preparing")
