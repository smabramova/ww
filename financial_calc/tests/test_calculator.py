

import pytest
from calculator import (
    calculate_simple_interest,
    calculate_compound_interest,
    calculate_tax,
)


def test_simple_interest_basic():
    assert calculate_simple_interest(1000, 10, 1) == 100
    assert calculate_simple_interest(2000, 5, 2) == 200


def test_simple_interest_zero():
    assert calculate_simple_interest(0, 10, 5) == 0
    assert calculate_simple_interest(1000, 0, 5) == 0


def test_simple_interest_negative():
    with pytest.raises(ValueError):
        calculate_simple_interest(-100, 10, 1)
    with pytest.raises(ValueError):
        calculate_simple_interest(100, -10, 1)
    with pytest.raises(ValueError):
        calculate_simple_interest(100, 10, -1)


def test_compound_interest_basic():
    assert round(calculate_compound_interest(1000, 10, 1, 1), 2) == 1100.00
    assert round(calculate_compound_interest(1000, 10, 2, 4), 2) == 1220.19


def test_compound_interest_zero():
    assert calculate_compound_interest(0, 10, 5) == 0
    assert calculate_compound_interest(1000, 0, 5) == 1000


def test_compound_interest_negative():
    with pytest.raises(ValueError):
        calculate_compound_interest(-100, 10, 1)
    with pytest.raises(ValueError):
        calculate_compound_interest(100, -10, 1)
    with pytest.raises(ValueError):
        calculate_compound_interest(100, 10, -1)


def test_compound_interest_invalid_n():
    with pytest.raises(ValueError):
        calculate_compound_interest(100, 10, 1, 0)
    with pytest.raises(ValueError):
        calculate_compound_interest(100, 10, 1, -4)
    with pytest.raises(ValueError):
        calculate_compound_interest(100, 10, 1, 2.5)



def test_tax_basic():
    assert calculate_tax(1000, 10) == 100
    assert calculate_tax(500, 20) == 100


def test_tax_zero():
    assert calculate_tax(0, 10) == 0
    assert calculate_tax(1000, 0) == 0


def test_tax_invalid_rate():
    with pytest.raises(ValueError):
        calculate_tax(1000, -5)
    with pytest.raises(ValueError):
        calculate_tax(1000, 150)


def test_tax_negative_amount():
    with pytest.raises(ValueError):
        calculate_tax(-100, 10)