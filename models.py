import random


class Fish:

    def __init__(self, name, price, weight=None):
        self.name = name
        self.price = price
        self.rare = False
        self.weight = weight if weight else round(random.uniform(0.5, 5.0), 2)

    def get_value(self):
        return self.price

    def __str__(self):
        return f"{self.name} ({self.weight} кг)"

    def __eq__(self, other):
        return isinstance(other, Fish) and self.name == other.name

    @classmethod
    def from_dict(cls, data):

        fish_class = RareFish if data.get("rare") else cls
        return fish_class(data["name"], data["price"], data["weight"])


class RareFish(Fish):

    def __init__(self, name, price, weight=None):
        super().__init__(name, price, weight)
        self.rare = True

    def get_value(self):
        return self.price * 2

    def __str__(self):
        return f"{super().__str__()} [РЕДКАЯ!]"


class Rod:

    def __init__(self, name, bonus):
        self.name = name
        self.bonus = bonus

    def __str__(self):
        return self.name


AVAILABLE_RODS = {
    "спиннинг": Rod("спиннинг", 0.5),
    "сеть": Rod("сеть", 0.0)
}


class Lake:

    def __init__(self, name, fish_list):
        self.name = name
        self._fish_list = fish_list

    def get_normal_fish(self):
        return [f for f in self._fish_list if not f.rare]

    def get_rare_fish(self):
        return [f for f in self._fish_list if f.rare]

    def get_all_fish_names(self):
        return [f.name for f in self._fish_list]


class Player:

    def __init__(self):
        self._money = 50
        self._inventory = {"червяк": 3, "блесна": 1, "мушка": 1}
        self._stats = {"total": 0, "rare": 0}
        self._rods = {"обычная удочка": Rod("обычная удочка", 0.0)}
        self._equipped_rod = "обычная удочка"
        self._caught = []
        self._last_catch = []
        self._available_for_sale = False
        self._luck_charges = 0
        self._beluga_charges = 0

    @property
    def money(self):
        return self._money

    @property
    def inventory(self):
        return self._inventory

    @property
    def stats(self):
        return self._stats

    @property
    def caught(self):
        return self._caught

    @property
    def luck_charges(self):
        return self._luck_charges

    @property
    def beluga_charges(self):
        return self._beluga_charges

    def add_luck(self, count=3):
        self._luck_charges += count

    def add_beluga(self, count=3):
        self._beluga_charges += count

    def consume_luck(self):
        if self._luck_charges > 0:
            self._luck_charges -= 1
            return True
        return False

    def consume_beluga(self):
        if self._beluga_charges > 0:
            self._beluga_charges -= 1
            return True
        return False

    def add_money(self, amount):
        self._money += amount

    def clear_caught(self):
        self._caught.clear()
        self._last_catch.clear()
        self._available_for_sale = False
        self._stats = {"total": 0, "rare": 0}

    def add_rod(self, rod_name):
        if rod_name in AVAILABLE_RODS:
            self._rods[rod_name] = AVAILABLE_RODS[rod_name]

    def equip_rod(self, rod_name):
        if rod_name in self._rods:
            self._equipped_rod = rod_name
            return True
        return False

    def get_equipped_rod(self):
        return self._rods[self._equipped_rod]

    def get_available_rods(self):
        return list(self._rods.keys())

    def use_bait(self, bait):
        if self._inventory.get(bait, 0) > 0:
            self._inventory[bait] -= 1
            return True
        return False

    def add_bait(self, bait, count=1):
        self._inventory[bait] = self._inventory.get(bait, 0) + count

    def spend_money(self, amount):
        if self._money >= amount:
            self._money -= amount
            return True
        return False

    def catch(self, fish):
        if fish:
            self._caught.append(fish)
            self._last_catch.append(fish)
            self._available_for_sale = True
            self._stats["total"] += 1
            if fish.rare:
                self._stats["rare"] += 1

    def sell(self):
        if not self._last_catch or not self._available_for_sale:
            return 0, []
        sold = list(self._last_catch)
        earned = sum(f.get_value() for f in sold)
        self._money += earned
        self._available_for_sale = False
        self._last_catch.clear()
        return earned, sold

    def get_last_catch_descriptions(self):
        return [str(f) for f in self._last_catch]

    def load_state(self, data):
        self._money = data["money"]
        self._inventory = data["inventory"]
        self._luck_charges = data.get("luck_charges", 0)
        self._beluga_charges = data.get("beluga_charges", 0)

        self._rods = {"обычная удочка": Rod("обычная удочка", 0.0)}
        for rod_name in data.get("available_rods", []):
            self.add_rod(rod_name)
        self.equip_rod(data["equipped_rod"])

        self.clear_caught()
        for f_dict in data.get("caught", []):
            self.catch(Fish.from_dict(f_dict))

        for f_dict in data.get("last_catch", []):
            self._last_catch.append(Fish.from_dict(f_dict))
        self._available_for_sale = len(self._last_catch) > 0


class Shop:

    def __init__(self):
        self._prices = {
            "червяк": 30, "мушка": 50, "блесна": 70,
            "russki_ice": 2000, "beluga": 6000,
            "сеть": 3000, "спиннинг": 7500
        }
        self._aliases = {
            "муш": "мушка", "черв": "червяк", "блес": "блесна",
            "russki": "russki_ice", "ice": "russki_ice",
            "beluga": "beluga", "белуга": "beluga",
            "сет": "сеть", "спин": "спиннинг"
        }

    def get_prices(self):
        return self._prices

    def _normalize_name(self, raw_name):
        raw_name = raw_name.lower()
        for alias, canonical in self._aliases.items():
            if alias in raw_name:
                return canonical
        return raw_name

    def buy(self, player, item_name, quantity=1):
        item_name = self._normalize_name(item_name)

        if item_name not in self._prices:
            return False, "Такого товара нет в магазине."
        if quantity <= 0:
            return False, "Количество должно быть больше нуля."

        if item_name in ("сеть", "спиннинг"):
            if item_name in player.get_available_rods():
                return False, f"У вас уже есть {item_name}."
            if quantity > 1:
                return False, "Снасти можно покупать только по одной."
            quantity = 1

        total_cost = self._prices[item_name] * quantity
        if not player.spend_money(total_cost):
            return False, f"Недостаточно монет. Нужно {total_cost}, у вас {player.money}."

        if item_name in ("червяк", "блесна", "мушка"):
            player.add_bait(item_name, quantity)
            return True, f"Вы купили {item_name} x{quantity} за {total_cost} монет."
        elif item_name == "russki_ice":
            player.add_luck(3 * quantity)
            return True, f"Вы купили Russki Ice x{quantity}. Шанс на редкую рыбу удвоен на {3 * quantity} забросов!"
        elif item_name == "beluga":
            player.add_beluga(3 * quantity)
            return True, f"Вы купили Beluga x{quantity}. Доп. улов активен на {3 * quantity} забросов!"
        elif item_name in ("сеть", "спиннинг"):
            player.add_rod(item_name)
            return True, f"Вы купили снасть: {item_name}. Теперь её можно экипировать!"