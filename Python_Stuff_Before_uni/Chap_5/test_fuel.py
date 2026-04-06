from Chap_3.fuel import convert, gauge

def test_convert():
    assert convert("1/4") == 0.25
    assert convert("3/4") == 0.75
    assert convert("2/4") == 0.5
    assert convert("0/4") == 0
    assert convert("4/4") == 1

def test_gauge():
    assert gauge(0.25) == "25%"
    assert gauge(0.75) == "75%"
    assert gauge(0.5) == "50%"
    assert gauge(0) == "E"
    assert gauge(1) == "F"