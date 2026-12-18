LAKE = "озеро"
RIVER = "река"
SEA = "море"


CARP = "карп"
PIKE = "щука"
PERCH = "окунь"
TROUT = "форель"
GRAYLING = "хариус"
BREAM = "лещ"
COD = "треска"
MACKEREL = "скумбрия"
FLOUNDER = "камбала"
GOLDFISH = "золотая рыбка"
STURGEON = "осётр"
SHARK = "акула"


WORM = "червяк"
LURE = "блесна"
FLY = "мушка"

GEAR_BASIC = "обычная удочка"
GEAR_SPINNING = "спиннинг"
GEAR_NET = "сеть"


gear_inventory = {
    GEAR_BASIC: 1,
    GEAR_SPINNING: 1,
    GEAR_NET: 1
}

all_fish = [
    {"name": CARP, "water": LAKE, "price": 60, "rare": False},
    {"name": PIKE, "water": LAKE, "price": 90, "rare": False},
    {"name": PERCH, "water": LAKE, "price": 50, "rare": False},
    {"name": GOLDFISH, "water": LAKE, "price": 500, "rare": True},
    {"name": TROUT, "water": RIVER, "price": 100, "rare": False},
    {"name": GRAYLING, "water": RIVER, "price": 85, "rare": False},
    {"name": BREAM, "water": RIVER, "price": 55, "rare": False},
    {"name": STURGEON, "water": RIVER, "price": 300, "rare": True},
    {"name": COD, "water": SEA, "price": 95, "rare": False},
    {"name": MACKEREL, "water": SEA, "price": 70, "rare": False},
    {"name": FLOUNDER, "water": SEA, "price": 80, "rare": False},
    {"name": SHARK, "water": SEA, "price": 400, "rare": True},
]


FISH = [f["name"] for f in all_fish]
prices = {f["name"]: f["price"] for f in all_fish}
caught = set()



def is_water(water):
    return water in (LAKE, RIVER, SEA)

def fish_count(water):
    return len([f for f in all_fish if f["water"] == water and not f["rare"]])

def fish_by_number(water, number):
    normal_fish = [f["name"] for f in all_fish if f["water"] == water and not f["rare"]]
    if 0 < number <= len(normal_fish):
        return normal_fish[number - 1]
    return None

def fish_price(fish):
    return prices.get(fish, 0)



def gen_available_fish(water):
    return [f["name"] for f in all_fish if f["water"] == water]

def gen_normal_fish(water):
    return [f["name"] for f in all_fish if f["water"] == water and not f["rare"]]

def gen_rare_fish(water):
    return [f["name"] for f in all_fish if f["water"] == water and f["rare"]]

def gen_rare_catch(caught_set):
    return [f["name"] for f in all_fish if f["rare"] and f["name"] in caught_set]

def gen_available_gear(gear_dict):
    return [g for g, count in gear_dict.items() if count > 0]

def gen_catch_descriptions(caught_set):
    rare_names = {f["name"] for f in all_fish if f["rare"]}
    return [f"{fish} (РЕДКАЯ!)" if fish in rare_names else fish for fish in caught_set]



def expensive_fish(prices_dict, threshold=80):
    return [f for f, p in prices_dict.items() if p > threshold]

def add_catch(catch_set, fish):
    catch_set.add(fish)
    return catch_set

def total_price(catch_set, prices_dict):
    return sum(prices_dict.get(f, 0) for f in catch_set)

def fish_upper(fish_list=None):
    if fish_list is None:
        fish_list = FISH
    return [f.upper() for f in fish_list]

def fishes_over_80():
    return [f for f, p in prices.items() if p > 80]