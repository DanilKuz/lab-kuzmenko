# Водоёмы
LAKE = "озеро"
RIVER = "река"
SEA = "море"

# Названия рыб
CARP = "карп"
PIKE = "щука"
PERCH = "окунь"

TROUT = "форель"
GRAYLING = "хариус"
BREAM = "лещ"

COD = "треска"
MACKEREL = "скумбрия"
FLOUNDER = "камбала"

# Список всех рыб
FISH = [CARP, PIKE, PERCH, TROUT, GRAYLING, BREAM, COD, MACKEREL, FLOUNDER]

# Словарь цен на рыбу
prices = {
    CARP: 60,
    PIKE: 90,
    PERCH: 50,
    TROUT: 100,
    GRAYLING: 85,
    BREAM: 55,
    COD: 95,
    MACKEREL: 70,
    FLOUNDER: 80,
}

# Множество пойманной рыбы
caught = set()


def is_water(water):
    return water == LAKE or water == RIVER or water == SEA


def fish_count(water):
    if water == LAKE:
        return 3
    elif water == RIVER:
        return 3
    elif water == SEA:
        return 3
    return 0


def fish_by_number(water, number):
    if water == LAKE:
        if number == 1:
            return CARP
        elif number == 2:
            return PIKE
        elif number == 3:
            return PERCH

    elif water == RIVER:
        if number == 1:
            return TROUT
        elif number == 2:
            return GRAYLING
        elif number == 3:
            return BREAM

    elif water == SEA:
        if number == 1:
            return COD
        elif number == 2:
            return MACKEREL
        elif number == 3:
            return FLOUNDER

    return None


def fish_price(fish):
    """Цена рыбы берётся из словаря prices."""
    return prices.get(fish, 0)


def expensive_fish(prices, threshold=80):
    """Возвращает список рыб, цена которых выше заданного порога."""
    return [f for f, p in prices.items() if p > threshold]


def add_catch(catch, f):
    """Добавляет рыбу в множество пойманной рыбы."""
    catch.add(f)
    return catch


def total_price(catch, prices):
    """Суммарная стоимость всех пойманных видов рыб."""
    return sum(prices.get(f, 0) for f in catch)


def fish_upper(fish_list=None):
    """Возвращает список названий рыб в верхнем регистре."""
    if fish_list is None:
        fish_list = FISH
    return [f.upper() for f in fish_list]


def fishes_over_80():
    """Генератор-пример: рыбы дороже 80 монет."""
    return [f for f, p in prices.items() if p > 80]