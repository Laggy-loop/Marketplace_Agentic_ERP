import importlib.util, os
from datetime import date, datetime, timedelta
def load(mod,path):
    spec=importlib.util.spec_from_file_location(mod,path); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
base=os.path.join(os.path.dirname(__file__),'..','addons')
inv=load('inv',os.path.join(base,'mall_market_inventory','logic.py'))
crm=load('crm',os.path.join(base,'mall_market_crm','logic.py'))
ctl=load('ctl',os.path.join(base,'mall_market_catalog','controllers','main.py'))

def test_daily_stock_confirmation_and_reserve():
    assert inv.is_stock_fresh(date.today()) is True
    assert inv.is_stock_fresh(date.today()-timedelta(days=1)) is False
    assert inv.reserve(5,2)==(2,3)
    try:
        inv.reserve(1,2); assert False
    except ValueError:
        pass

def test_consolidation_single_shipment():
    plan=inv.consolidation_plan([{"shop_id":1,"state":"received"},{"shop_id":2,"state":"packed"}])
    assert plan["can_ship"] is True and plan["package_count"]==1
    plan=inv.consolidation_plan([{"shop_id":1,"state":"waiting"}])
    assert plan["can_ship"] is False

def test_sla_and_shop_health():
    created=datetime(2026,12,18,10,0)
    assert crm.sla_state("stock_out",created,created+timedelta(hours=1))=="on_track"
    assert crm.sla_state("stock_out",created,created+timedelta(hours=5))=="breached"
    assert crm.shop_health(1,1000,0.005,0.005)=="good"
    assert crm.shop_health(30,1000,0.01,0.01)=="at_risk"

def test_replacement_shop_and_catalog_search():
    offers=[{"shop_id":1,"price":100,"stock":0,"visible":True,"product_name":"Lipstick","product_code":"COS-001"},
            {"shop_id":2,"price":120,"stock":3,"visible":True,"product_name":"Lipstick","product_code":"COS-001"}]
    assert crm.suggest_replacement_shop(offers,1)["shop_id"]==2
    assert [o["shop_id"] for o in ctl.search_offers(offers,"cos-001")]==[2]
    assert [o["shop_id"] for o in ctl.shop_page_offers(offers,2)]==[2]

if __name__=="__main__":
    test_daily_stock_confirmation_and_reserve(); test_consolidation_single_shipment()
    test_sla_and_shop_health(); test_replacement_shop_and_catalog_search()
    print("inventory+crm+catalog ok")
