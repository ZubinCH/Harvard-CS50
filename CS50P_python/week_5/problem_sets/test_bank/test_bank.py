from bank import value

def test_hello():
    assert value("Hello") == 0
    assert value("Hello, Zubin") == 0
    assert value("hello, Zubin") == 0

def test_other_h():
    assert value("Hey") == 20
    assert value("How are you and hello, Zubin") == 20

def test_other():
    assert value("What's up?") == 100
    assert value("Wait a minute!") == 100
    assert value("Greetings") == 100