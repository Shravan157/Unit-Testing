from app.functions import add,subtract
import pytest

    
@pytest.mark.parametrize("a,b,expected",[
    (10,50,60),
    (-1,-1,-2),
    (0,0,0)
])
def test_add(a,b,expected):
    result = add(a,b)
    assert result == expected
    
@pytest.mark.parametrize("a,b,expected",[
    (10,50,-40),
    (-1,-1,0),
    (0,0,0)
])   
def test_subtract(a,b,expected):
    result = subtract(a,b)
    assert result == expected