import json
import os


class SaveManager:
    @staticmethod
    def save(player, current_water, filepath):
        state = {
            "money": player.money,
            "inventory": player.inventory,
            "available_rods": player.get_available_rods(),
            "equipped_rod": player.get_equipped_rod().name,
            "current_water": current_water,
            "luck_charges": player.luck_charges,
            "beluga_charges": player.beluga_charges,
            "caught": [{"name": f.name, "price": f.price, "weight": f.weight, "rare": f.rare} for f in player.caught],
            "last_catch": [{"name": f.name, "price": f.price, "weight": f.weight, "rare": f.rare} for f in
                           player._last_catch]
        }
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=4)

    @staticmethod
    def load(filepath):
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"Файл {filepath} не найден.")

        with open(filepath, "r", encoding="utf-8") as f:
            try:
                data = json.load(f)
            except json.JSONDecodeError:
                raise ValueError("Файл повреждён или содержит некорректный JSON.")

        required = ["money", "inventory", "equipped_rod", "current_water", "caught"]
        for key in required:
            if key not in data:
                raise ValueError(f"Отсутствует обязательный ключ: {key}")
        return data