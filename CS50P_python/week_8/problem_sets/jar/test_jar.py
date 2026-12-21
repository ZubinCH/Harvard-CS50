from jar import Jar
import pytest


def test_init():
    jar = Jar()
    assert jar.capacity == 12

    with pytest.raises(ValueError):
        jar = Jar(capacity=-2)
        jar = Jar(capacity=12, size=-2)

def test_str():
    jar = Jar()

    jar.deposit(5)
    assert str(jar) == "🍪🍪🍪🍪🍪"

    jar.withdraw(4)
    assert str(jar) == "🍪"

def test_deposit():
    jar = Jar()

    jar.deposit(5)

    assert jar.size == 5

    with pytest.raises(ValueError):
        jar.deposit(10)


def test_deposit_boundaries():
    jar = Jar(capacity=12)

    jar.deposit(12)
    assert jar.size == 12

    with pytest.raises(ValueError):
        jar.deposit(1)


def test_withdraw_init():
    jar = Jar()

    with pytest.raises(ValueError):
        jar.withdraw(10)

def test_withdraw_boundaries():
    jar = Jar(capacity=12, size=12)

    jar.withdraw(12)
    assert jar.size == 0

    with pytest.raises(ValueError):
        jar.withdraw(1)

def test_withdraw():
    jar = Jar()

    jar.deposit(11)
    assert jar.size == 11

    jar.withdraw(5)
    assert jar.size == 6

    jar.withdraw(1)
    assert jar.size == 5