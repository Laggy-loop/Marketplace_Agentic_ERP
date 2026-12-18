from odoo import fields, models
from odoo.exceptions import UserError
from .logic import is_stock_fresh, reserve

class StockLocation(models.Model):
    """Adapted from warehouse locations: shop shelf vs mall dispatch."""
    _name = "mall.market.stock.location"
    _description = "Stock location"
    name = fields.Char(required=True)
    kind = fields.Selection([("shop","Shop"),("dispatch","Mall dispatch"),("returns","Returns")], default="shop")
    shop_id = fields.Many2one("mall.market.shop")

class StockQuant(models.Model):
    _name = "mall.market.stock.quant"
    _description = "Shop stock quantity"
    offer_id = fields.Many2one("mall.market.shop.offer", required=True)
    location_id = fields.Many2one("mall.market.stock.location")
    quantity = fields.Integer(default=0)
    reserved = fields.Integer(default=0)
    confirmed_date = fields.Date()

    def action_confirm_today(self):
        for rec in self:
            rec.confirmed_date = fields.Date.today()

    def action_reserve(self, quantity):
        for rec in self:
            if not is_stock_fresh(rec.confirmed_date):
                raise UserError("Shop must confirm stock today before reservation")
            _, remaining = reserve(rec.quantity - rec.reserved, quantity)
            rec.reserved += quantity
            return remaining

class Picking(models.Model):
    """Adapted from stock picking: shop prepares, dispatch consolidates."""
    _name = "mall.market.picking"
    _description = "Picking"
    order_id = fields.Many2one("mall.market.order", required=True)
    shop_id = fields.Many2one("mall.market.shop", required=True)
    state = fields.Selection([("waiting","Waiting"),("preparing","Preparing"),("ready","Ready"),("handed_over","Handed to dispatch")], default="waiting")
    line_ids = fields.One2many("mall.market.picking.line","picking_id")

class PickingLine(models.Model):
    """Adapted from stock move lines."""
    _name = "mall.market.picking.line"
    _description = "Picking line"
    picking_id = fields.Many2one("mall.market.picking", required=True)
    product_id = fields.Many2one("mall.market.product", required=True)
    quantity = fields.Integer(default=1)
    done_quantity = fields.Integer(default=0)
