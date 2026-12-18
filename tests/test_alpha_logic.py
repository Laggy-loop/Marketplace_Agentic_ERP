import importlib.util, os
def load(mod,path):
    spec=importlib.util.spec_from_file_location(mod,path); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
base=os.path.join(os.path.dirname(__file__),'..','addons')
order=load('order_logic',os.path.join(base,'mall_market_order','logic.py'))
def test_allocation_across_shops():
    offers=[{"id":1,"price":100,"stock":1,"prep_hours":2,"visible":True},{"id":2,"price":120,"stock":5,"prep_hours":1,"visible":True}]
    assert [(o["id"],q) for o,q in order.allocate_line(3,offers)]==[(1,1),(2,2)]
def test_approval_guardrail():
    assert order.requires_human_approval(1000,0) is True
if __name__=="__main__":
    test_allocation_across_shops(); test_approval_guardrail(); print("alpha logic ok")
