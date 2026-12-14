from fuel import convert, gauge
from pytest import raises

def test_valid_convert():
    assert convert("3/4") == 75
    assert convert("1/4") == 25
    assert convert("4/4") == 100
    assert convert("0/4") == 0

def test_division_by_zero():
    with raises(ZeroDivisionError):
        convert("4/0")

def test_out_of_bounds():
    with raises(ValueError):
        convert("5/4")
        convert("-5/2")
    

def test_float_convert():
    with raises(ValueError):
        convert("2.5/5")
        convert("25.2/26")

def test_gauge_valid():
    assert gauge(99) == "F"
    assert gauge(100) == "F"
    assert gauge(0) == "E"
    assert gauge(1) == "E"
    assert gauge(25) == "25%"