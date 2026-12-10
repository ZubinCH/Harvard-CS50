from twittr import shorten

def test_default():
    assert shorten("Twitter") == "Twttr"

def test_other():
    assert shorten("What's your name?") == "Wht's yr nm?"
    assert shorten("CS50") == "CS50"