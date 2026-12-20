from numb3rs import validate


# Valid inputs
def test_valid_validate():
    assert validate("255.255.255.255")
    assert validate("127.0.0.1")
    assert validate("1.1.1.1")
    assert validate("0.1.128.10")

# Trailing zeros
def test_trailing_zeros():
    assert not validate("012.01.23.2")
    assert not validate("1.1.01.1")
    assert not validate("1.1.2.03")

# Incorrect format
def test_incorrect_format():
    assert not validate("cat")
    assert not validate("12.123.12")
    assert not validate("127.127.127.127.127")
    assert not validate("512.512.512.512")
