from odoo import fields, models

class Product(models.Model):
    _name = "mall.market.product"
    _description = "Mall catalog product"
    name = fields.Char(required=True)
    code = fields.Char(index=True)
    category = fields.Char()

class ShopOffer(models.Model):
    """Adapted from supplier offer: shop sets its own price and stock."""
    _name = "mall.market.shop.offer"
    _description = "Shop offer"
    shop_id = fields.Many2one("mall.market.shop", required=True)
    product_id = fields.Many2one("mall.market.product", required=True)
    price = fields.Float(required=True)
    discount_price = fields.Float()
    stock = fields.Integer(default=0)
    prep_hours = fields.Float(default=4.0)
    visible = fields.Boolean(default=True)
    stock_confirmed_date = fields.Date(help="Daily stock confirmation by the shop")
