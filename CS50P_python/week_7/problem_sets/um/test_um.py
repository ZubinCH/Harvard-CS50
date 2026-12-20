from um import count


def test_count_greater_than_zero():
    assert count("um, um, um") == 3
    assert count("um?") == 1
    assert count("Hello, um, hi") == 1

def test_zero_ums():
    assert not count("cat")
    assert not count("Dear Anthony,")
    assert not count("What's up David?")

def test_um_substrings():
    assert count("Hey, um, thanks for the album") == 1
    assert not count("umbrella")
    assert count("Um, an umbilical cord") == 1

