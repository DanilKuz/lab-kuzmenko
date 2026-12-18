import pytest
from fishing_data import (
    prices, add_catch, total_price, expensive_fish, fish_upper,
    CARP, PIKE, PERCH, TROUT, FLOUNDER
)

def test_expensive_fish():
    result = expensive_fish(prices, 80)
    assert TROUT in result
    assert PIKE in result
    assert PERCH not in result
    assert FLOUNDER not in result
    assert expensive_fish(prices, 1000) == []

def test_add_catch():
    catch = set()
    add_catch(catch, PERCH)
    add_catch(catch, PIKE)
    add_catch(catch, PERCH)
    assert catch == {PERCH, PIKE}

def test_total_price():
    assert total_price(set(), prices) == 0
    assert total_price({PERCH, PIKE}, prices) == prices[PERCH] + prices[PIKE]
    assert total_price({PERCH, "неизвестная"}, prices) == prices[PERCH]

def test_fish_upper():
    assert fish_upper([CARP, PIKE]) == [CARP.upper(), PIKE.upper()]

