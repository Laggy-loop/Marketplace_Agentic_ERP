# Mall Market ERP — Marketplace Agentic ERP

Alpha 1.0 in progress (public repository). Target product: a mall marketplace ERP on Odoo 20.0 Community. Shops get a storefront page inside the mall site, customers buy across shops in one basket, the mall dispatch unit consolidates and ships once, payment goes through the mall gateway, and shops are settled the next morning minus a service fee.

## Current status
- **Proven:** Phase 1 clean install of the seven existing Odoo 20.0 Community addons (`mall_market_core`, `mall_market_catalog`, `mall_market_order`, `mall_market_fulfillment`, `mall_market_payment`, `mall_market_inventory`, `mall_market_crm`) on a fresh database with PostgreSQL 18, sample data and in-Odoo tests in throwaway Docker. See `docs/demo/phase-1.13.md` and `docs/reports/phase-1.13.md`.
- **Existing foundations:** Odoo list/form views and actions for the current models, security groups and access permissions, shop isolation, fictional sample mall/shops/products/offers, existing inventory and CRM models, public catalog shop-page and search controllers, and pure-logic tests.
- **Not built yet:** end-to-end order flow (basket, allocation, payment reservation, operator approval, handover/consolidation/shipping, two-approval settlement), policy settings service, public REST catalog API (SRS API-01..06), agent module (`mall_market_agent`) and reference agents, React frontend, customer OTP login, Docker Compose environment, and final release notes. See `docs/FEATURE-STATUS.md` for the live requirement status.
- No real shop, customer, supplier or payment data. No live payment gateway, keys or secrets. Alpha 1.0 is a demonstration/development tool and moves no real money.

## Product rules locked in PRD
- Mall is the customer; shops only sell.
- Shops pay a low fixed monthly fee on rent; about 3% of invoice is deducted for payment/shipping services.
- Prices and discounts belong fully to shops; mall never edits them.
- Inventory is live and confirmed daily by shops; stock is reserved at payment.
- Complementary-product recommendations; no paid visibility. Good or new shops may get homepage banners.
- Roles: operator, shop, customer, support, lead.
- Future: multi-agent ERX layer; agents follow up work invisibly for shops.

## Run Odoo 20 with the seven addons (clean checkout, throwaway Docker)
Prerequisites: Docker Desktop running, Git Bash (`D:\Git\bin\bash.exe` on Windows; a WSL `bash` stub may not work), port 8069 free, and pull access to the images. The verified block uses `docker.1ms.run/library/odoo:20.0` because Docker Hub was blocked on the verification machine; on a normal network use `odoo:20.0` or your reachable mirror (same for the PostgreSQL image if needed).

Run from the repository root of a clean checkout (Git Bash on Windows needs `MSYS_NO_PATHCONV=1` so Docker container paths are not rewritten):

```bash
export MSYS_NO_PATHCONV=1
HOST_ADDONS="$PWD/addons"
if command -v cygpath >/dev/null 2>&1; then HOST_ADDONS="$(cygpath -m "$HOST_ADDONS")"; fi
docker network create mm-114-demo-net
docker run -d --name mm-114-demo-pg --network mm-114-demo-net \
  -e POSTGRES_USER=odoo -e POSTGRES_PASSWORD=odoo -e POSTGRES_DB=postgres \
  pgvector/pgvector:0.8.7-pg18-trixie
for i in $(seq 1 30); do docker exec mm-114-demo-pg pg_isready -U odoo && break; sleep 1; done
docker run --rm --name mm-114-demo-install --network mm-114-demo-net \
  -v "$HOST_ADDONS:/mnt/extra-addons:ro" --entrypoint odoo \
  docker.1ms.run/library/odoo:20.0 server -d mm_demo \
  -i mall_market_core,mall_market_catalog,mall_market_order,mall_market_fulfillment,mall_market_payment,mall_market_inventory,mall_market_crm \
  --db_host=mm-114-demo-pg --db_port=5432 -r odoo -w odoo \
  --addons-path=/mnt/extra-addons,/usr/lib/python3/dist-packages/odoo/addons \
  --without-demo=true --stop-after-init --test-enable \
  --test-tags /mall_market_core,/mall_market_catalog,/mall_market_order,/mall_market_fulfillment,/mall_market_payment,/mall_market_inventory,/mall_market_crm \
  --log-level=test
docker run -d --name mm-114-demo-odoo --network mm-114-demo-net \
  -p 127.0.0.1:8069:8069 \
  -v "$HOST_ADDONS:/mnt/extra-addons:ro" --entrypoint odoo \
  docker.1ms.run/library/odoo:20.0 server -d mm_demo \
  --db_host=mm-114-demo-pg --db_port=5432 -r odoo -w odoo \
  --addons-path=/mnt/extra-addons,/usr/lib/python3/dist-packages/odoo/addons \
  --without-demo=true --http-port=8069
for i in $(seq 1 30); do docker exec mm-114-demo-odoo python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8069/web/login')" >/dev/null 2>&1 && break; sleep 1; done
docker exec mm-114-demo-pg psql -U odoo -d mm_demo -t -A -F '|' \
  -c "select (select count(*) from mall_market_mall), (select count(*) from mall_market_shop), (select count(*) from mall_market_product), (select count(*) from mall_market_shop_offer);"
```

Expect the install command to exit 0 with Odoo tests `0 failed, 0 error(s)` (including the catalog, core and CRM addon tests), the final query to print `1|3|3|3`, and Odoo to serve at `http://127.0.0.1:8069` (Odoo's default local admin login for this throwaway database is `admin` / `admin`; never reuse it for real data). Stop and remove the throwaway containers when done:

```bash
docker rm -f mm-114-demo-odoo
docker rm -f -v mm-114-demo-pg
docker network rm mm-114-demo-net
```

Not automated here: there is no `scripts/demo.sh`, no `deploy/` Docker Compose environment, no `.env` configuration, and no seed script (sample data comes from the addons' XML data files). The block is copy-paste commands, not a script; pull access, image name, free port 8069 and Docker being installed/running are manual prerequisites. The end-to-end order flow, agent module and React frontend do not exist yet, so this starts only Odoo with the seven addons and sample data.

## Run the frontend demo
Open `frontend/index.html` in a browser. This is the existing static demo, not the React frontend planned for a later phase.

## Tests
Pure-logic tests (no Odoo): `python3 -m pytest tests -q` (needs pytest). In-Odoo tests run against real Odoo 20.0/PostgreSQL in the clean-checkout block above or via `docs/demo/phase-1.13.md`.

## License
AGPL-3.0. See `LICENSE`.
