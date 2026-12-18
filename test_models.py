import pytest
from models import Fish, RareFish, Player, Lake, Rod


def test_polymorphism_str_and_value():
    normal = Fish("карп", 60, weight=2.5)
    rare = RareFish("золотая рыбка", 500, weight=1.0)

    assert str(normal) == "карп (2.5 кг)"
    assert str(rare) == "золотая рыбка (1.0 кг) [РЕДКАЯ!]"

    assert normal.get_value() == 60
    assert rare.get_value() == 1000


@pytest.mark.parametrize("fish_class, expected_str", [
    (Fish, "карп (1.0 кг)"),
    (RareFish, "карп (1.0 кг) [РЕДКАЯ!]")
])
def test_str_parametrized(fish_class, expected_str):
    f = fish_class("карп", 50, weight=1.0)
    assert str(f) == expected_str


def test_player_encapsulation():
    p = Player()
    assert p.money == 50
    assert p.inventory["червяк"] == 3
    assert p.stats["total"] == 0

    p.add_bait("червяк")
    assert p.inventory["червяк"] == 4


def test_player_catch_and_sell():
    p = Player()
    f1 = Fish("щука", 90)
    f2 = RareFish("акула", 400)

    p.catch(f1)
    p.catch(f2)

    assert p.stats["total"] == 2
    assert p.stats["rare"] == 1

    initial_money = p.money
    earned, sold = p.sell()

    assert earned == 890  # 90 + (400 * 2)
    assert p.money == initial_money + 890
    assert len(p._last_catch) == 0