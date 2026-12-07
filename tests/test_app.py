import pytest
from app import (
    add,
    subtract,
    multiply,
    divide,
    is_even,
    calculate_average
)
def test_add():
    assert add(10, 5) == 15
def test_subtract():
    assert subtract(10, 5) == 5
def test_multiply():
    assert multiply(10, 5) == 50
def test_divide():
    assert divide(10, 5) == 2
def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)
def test_is_even():
    assert is_even(10) is True
    assert is_even(7) is False
def test_calculate_average():
    assert calculate_average([10, 20, 30]) == 20
def test_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])