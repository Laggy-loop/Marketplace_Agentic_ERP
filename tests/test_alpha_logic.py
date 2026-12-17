def settlement(total, fee_rate=0.03):
    fee=round(total*fee_rate); return total-fee, fee
def test_settlement():
    assert settlement(1000000)==(970000,30000)
def test_multi_shop_basket():
    cart=[("مانتو",1800000,"بوتیک"),("رژ",320000,"آرایشی")]
    assert len({c[2] for c in cart})==2
if __name__=="__main__":
    test_settlement(); test_multi_shop_basket(); print("alpha logic ok")
