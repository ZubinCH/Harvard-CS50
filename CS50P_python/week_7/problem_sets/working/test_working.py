from working import convert
import pytest

def test_valid_pattern():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("9 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("9:00 AM to 5 PM") == "09:00 to 17:00"
    assert convert("12:23 PM to 2:42 AM") == "12:23 to 02:42"

def test_invalid_pattern():
    with pytest.raises(ValueError):
        convert("cat")
        convert("9 AM till 5 PM")
        convert("09:00 to 17:00")
        convert("9:33 AM to 5:232 PM")
        convert("012:42 PM to 11 PM")
        convert("12:42 MM to 11 PM")


def test_invalid_conditionals():
    with pytest.raises(ValueError):
        convert("21:00 AM to 5 PM")
        convert("12:92 AM to 5:00 PM")
        convert("12:00 AM to 15:00 PM")
        convert("12:00 AM to 5:90 PM")
