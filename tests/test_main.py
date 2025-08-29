import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from my_module.main import *

def test_add():
    assert add(2, 3) == 5

def test_minus():
    assert minus(5, 3) == 2