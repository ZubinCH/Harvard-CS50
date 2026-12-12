from plates import is_valid

def test_valid():
    assert is_valid("CS50")
    assert is_valid("AA2121")
    assert is_valid("ZC2035")

def test_invalid_zero_placement():
    assert not is_valid("CS05")
    assert not is_valid("ZC0235")
    assert not is_valid("AA0121")

def test_invalid_number_platement():
    assert not is_valid("CS50P")
    assert not is_valid("AA21A2")

def test_invalid_characters():
    assert not is_valid("Hey yo")
    assert not is_valid("PI3.14")

def test_invalid_length():
    assert not is_valid("H")
    assert not is_valid("OUTATIME")