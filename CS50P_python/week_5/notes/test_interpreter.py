from interpreter import calc
from math import nan, isnan
import pytest


def test_add_subtract():
    assert calc("4 + 3") == 7

def test_mult():
    assert calc("5 * 9") == 45
    assert calc("5 * 5") == 25

def test_division():
    assert isnan(calc("7 / 0 "))



'''
def test_str():
    with pytest.raises(TypeError):
        calc("-5 - 2")


'''

