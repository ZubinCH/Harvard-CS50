from seasons import days, convert
import pytest

def test_days_valid():
    assert days("2025-12-22") == 365
    assert days("2024-12-22") == 730
    assert days("2026-12-21") == 1


def test_days_invalid():
    with pytest.raises(ValueError):
        assert days("2025-22-22")
        assert days("123-01-23")
        assert days("2025-1-23")
        assert days("2025-01-41")
        assert days("cat")

def test_convert_valid():
    assert convert(1) == "One thousand, four hundred forty minutes"
    assert convert(2) == "Two thousand, eight hundred eighty minutes"

def test_convert_invalid():
    with pytest.raises(ValueError):
        assert convert("cat")
        assert convert(5.2)
