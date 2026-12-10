import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from importlib import import_module

hello = import_module("hello").hello

def test_default():
    assert hello() == "Hello, world"

def test_arg():
    assert hello("David") == "Hello, David"