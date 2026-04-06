from Chap_1.bank import value

def test_value():
    assert value("hello") == 0
    assert value("hi") == 20
    assert value("hey") == 20
    assert value("world") == 100