# Mall Market ERP — Marketplace Agentic ERP

Alpha 0.3 (private). A mall marketplace ERP on Odoo Community: shops get a storefront page inside the mall site, customers buy across shops in one basket, the mall dispatch unit consolidates and ships once, payment goes through the mall gateway, and shops are settled the next morning minus a service fee.

## Alpha scope
- Order, inventory, settlement only.
- Separate small frontend demo in `frontend/` for visual testing.
- Odoo addons in `addons/`: core, catalog, order, fulfillment, payment, inventory, crm.
- Alpha 0.3 transferred the remaining reusable ERP parts so a later coding agent does not rewrite them: Odoo list/form views and actions for every model, security groups and access rules for operator/shop/customer/support/lead, record rules (shop sees own shop, support sees assigned cases), fictional sample mall/shops/products/offers, deeper inventory (locations, quants, daily stock confirmation, reservation at payment, picking and consolidation), CRM/SLA/exception handling with replacement-shop suggestion, public catalog controllers (shop page + search by name/code), and adapted tests.
- Still not transferred: legacy brand/domain/taxonomy/master data, migrations, snapshots, production reports, real data, SMS/payment-gateway configuration, dynamic pricing, and full accounting/invoicing (out of alpha scope). Clean install on Odoo 20 Community is not yet proven in a real Odoo environment; syntax, XML and pure-logic tests are verified.
- No real shop, customer, or supplier data. No legacy brand or domain data.

## Product rules locked in PRD
- Mall is the customer; shops only sell.
- Shops pay a low fixed monthly fee on rent; about 3% of invoice is deducted for payment/shipping services.
- Prices and discounts belong fully to shops; mall never edits them.
- Inventory is live and confirmed daily by shops; stock is reserved at payment.
- Complementary-product recommendations; no paid visibility. Good or new shops may get homepage banners.
- Roles: operator, shop, customer, support, lead.
- Future: multi-agent ERX layer; agents follow up work invisibly for shops.

## Run the frontend demo
Open `frontend/index.html` in a browser.

## Tests
`python3 -m pytest tests -q` or `python3 tests/test_alpha_logic.py`

## License
AGPL-3.0. See `LICENSE`.
