
from swap import swap
def test_swap():
    a, b = swap(10, 20)
    assert a == 20
    assert b == 10

