import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from my_module.main import add

def test_add():
    assert add(2, 3) == 5
