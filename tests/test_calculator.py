import pytest
from calculator import *

def test_simple_interest():
    assert calculate_simple_interest(1000, 5, 2) == 100.0
    assert calculate_simple_interest(500, 10, 3) == 150.0
    assert calculate_simple_interest(0, 5, 2) == 0

def test_simple_interest_negative():
    with pytest.raises(ValueError):
        calculate_simple_interest(-100, 5, 2)

def test_compound_interest():
    assert calculate_compound_interest(1000, 5, 2) == 1102.5
    assert calculate_compound_interest(1000, 5, 2, 4) == pytest.approx(1104.9, 0.1)

def test_compound_interest_n_negative():
    with pytest.raises(ValueError):
        calculate_compound_interest(1000, 5, 2, -1)

def test_tax():
    assert calculate_tax(1000, 20) == 200.0
    assert calculate_tax(5000, 13) == 650.0
    assert calculate_tax(0, 20) == 0

def test_tax_invalid():
    with pytest.raises(ValueError):
        calculate_tax(1000, -5)