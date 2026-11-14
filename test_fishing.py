from fishing_data import (
    prices,
    FISH,
    add_catch,
    total_price,
    expensive_fish,
    fish_upper,
    CARP,
    PIKE,
    PERCH,
    TROUT,
    GRAYLING,
    BREAM,
    COD,
    MACKEREL,
    FLOUNDER,
)


def test_expensive_fish():
    result = expensive_fish(prices, 80)
    # Дороже 80: щука(90), форель(100), хариус(85), треска(95)
    assert TROUT in result
    assert PIKE in result
    assert GRAYLING in result
    assert COD in result
    # Не дороже 80: окунь(50), карп(60), лещ(55), скумбрия(70), камбала(80)
    assert PERCH not in result
    assert CARP not in result
    assert BREAM not in result
    assert MACKEREL not in result
    assert FLOUNDER not in result  # ровно 80 — не входит (>)
    for f in result:
        assert prices[f] > 80
    # Другой порог
    assert expensive_fish(prices, 0) == list(prices.keys())
    assert expensive_fish(prices, 1000) == []


def test_add_catch():
    catch = set()
    add_catch(catch, PERCH)
    add_catch(catch, PIKE)
    add_catch(catch, PERCH)  # повтор — множество не растёт
    add_catch(catch, TROUT)
    assert catch == {PERCH, PIKE, TROUT}
    assert len(catch) == 3


def test_total_price():
    assert total_price(set(), prices) == 0
    assert total_price({PERCH}, prices) == prices[PERCH]
    assert total_price({PERCH, PIKE}, prices) == prices[PERCH] + prices[PIKE]
    sample = {CARP, COD, MACKEREL}
    assert total_price(sample, prices) == (
        prices[CARP] + prices[COD] + prices[MACKEREL]
    )
    # Неизвестная рыба не ломает подсчёт
    assert total_price({PERCH, "неизвестная"}, prices) == prices[PERCH]


def test_fish_upper():
    result = fish_upper([CARP, PIKE])
    assert result == [CARP.upper(), PIKE.upper()]
    for name in result:
        assert name == name.upper()

    all_upper = fish_upper()
    assert len(all_upper) == len(FISH)
    assert all(f == f.upper() for f in all_upper)


if __name__ == "__main__":
    test_expensive_fish()
    test_add_catch()
    test_total_price()
    test_fish_upper()
    print("Все тесты пройдены успешно!")