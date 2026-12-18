from odoo import fields, models

class Mall(models.Model):
    _name = "mall.market.mall"
    _description = "Mall"
    name = fields.Char(required=True)
    shop_ids = fields.One2many("mall.market.shop", "mall_id")

class Shop(models.Model):
    _name = "mall.market.shop"
    _description = "Shop inside a mall"
    name = fields.Char(required=True)
    mall_id = fields.Many2one("mall.market.mall", required=True)
    category = fields.Selection([("cosmetics", "Cosmetics"), ("clothing", "Clothing"), ("electronics", "Electronics"), ("other", "Other")], default="other")
    active = fields.Boolean(default=True)
    monthly_fee = fields.Float(help="Low fixed monthly fee on top of rent")
    page_title = fields.Char()
    page_banner = fields.Binary()

class ResUsers(models.Model):
    _inherit = "res.users"
    shop_ids = fields.Many2many("mall.market.shop", string="Shops")
