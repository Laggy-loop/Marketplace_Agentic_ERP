import importlib.util, os
def load(mod,path):
    spec=importlib.util.spec_from_file_location(mod,path); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
base=os.path.join(os.path.dirname(__file__),'..','addons')
pay=load('pay',os.path.join(base,'mall_market_payment','logic.py'))
cat=load('cat',os.path.join(base,'mall_market_catalog','logic.py'))
def test_settlement():
    assert pay.settlement_split(1000000)=={"total":1000000,"fee":30000,"shop_amount":970000}
def test_catalog_visibility():
    offers=[{"visible":True,"stock":2,"shop_active":True},{"visible":False,"stock":2,"shop_active":True},{"visible":True,"stock":0,"shop_active":True}]
    assert len(cat.visible_offers(offers))==1
if __name__=="__main__":
    test_settlement(); test_catalog_visibility(); print("settlement+catalog ok")
