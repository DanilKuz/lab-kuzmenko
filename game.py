import random
from models import Fish, RareFish, Lake, Player, Shop
from storage import SaveManager


class Game:
    def __init__(self):
        self.player = Player()
        self.shop = Shop()
        self.current_water = None
        self.save_file = "fishing_save.json"

        self.lakes = {
            "озеро": Lake("озеро", [
                Fish("карп", 60), Fish("щука", 600), Fish("окунь", 50), RareFish("золотая рыбка", 900)
            ]),
            "река": Lake("река", [
                Fish("форель", 100), Fish("хариус", 85), Fish("лещ", 55), RareFish("осётр", 300)
            ]),
            "море": Lake("море", [
                Fish("треска", 95), Fish("скумбрия", 70), Fish("камбала", 80), RareFish("акула", 400)
            ])
        }

        self.river_quote = (
            "Я в своём познании настолько преисполнился, что я как будто бы уже "
            "сто триллионов миллиардов лет проживаю на триллионах и триллионах таких же планет, "
            "понимаешь, как эта Земля. Мне уже этот мир абсолютно понятен, и я здесь ищу только одного: "
            "покоя, умиротворения и вот этой гармонии от слияния с бесконечно вечным."
        )

    def show_help(self):
        print("\nКоманды:")
        print("  озеро / река / море — выбрать водоём")
        print("  снасть       — сменить текущую снасть")
        print("  магазин      — открыть магазин")
        print("  ловить       — начать рыбалку")
        print("  статус       — показать инвентарь и улов")
        print("  продать      — продать последний улов")
        print("  цены         — посмотреть цены на рыбу")
        print("  save / load  — сохранить / загрузить игру")
        print("  помощь       — показать это меню")
        print("  выход        — завершить игру")

    def open_shop(self):
        print("\n--- МАГАЗИН ---")
        prices = self.shop.get_prices()

        print("Приманки:")
        print(f"  Червяк: {prices['червяк']} монет")
        print(f"  Мушка: {prices['мушка']} монет (+10% к находке)")
        print(f"  Блесна: {prices['блесна']} монет (+10% к редкости)")

        print("\nСнасти:")
        print(f"  Сеть: {prices['сеть']} монет (ловит 2-3 рыбы)")
        print(f"  Спиннинг: {prices['спиннинг']} монет (+50% шанс редкой рыбы)")

        print("\nЭликсиры:")
        print(f"  Russki Ice: {prices['russki_ice']} монет (x2 шанс редкой рыбы на 3 клева)")
        print(
            f"  Beluga: {prices['beluga']} монет (доп. улов: щука и золотая рыбка на 3 клева) (раскрывает свой потенциал на озере)")

        print("------------------------")
        print("Примеры: 'купить мушек 5', 'купить russki ice', 'купить спиннинг'")
        print("Для выхода введите: 'выход'")

        while True:
            cmd = input("\nМагазин > ").strip().lower()
            if cmd in ("выход", "exit", "назад"):
                break

            parts = cmd.split(maxsplit=1)
            if len(parts) < 2 or parts[0] != "купить":
                print("Используйте: 'купить [название] [кол-во]'.")
                continue

            rest = parts[1]
            qty = 1
            item_raw = rest

            sub_parts = rest.rsplit(maxsplit=1)
            if len(sub_parts) == 2 and sub_parts[1].isdigit():
                item_raw = sub_parts[0]
                qty = int(sub_parts[1])

            _, message = self.shop.buy(self.player, item_raw, qty)
            print(message)

    def status(self):
        print("\n--- СТАТУС ---")
        print(f"Монеты: {self.player.money}")
        print(f"Приманки: {self.player.inventory}")
        print(f"Снасти: {', '.join(self.player.get_available_rods())}")
        print(f"Экипировано: {self.player.get_equipped_rod()}")

        stats = self.player.stats
        print(f"Поймано: {stats['total']} (редких: {stats['rare']})")

        if self.player.luck_charges > 0:
            print(f"✨ Russki Ice: еще {self.player.luck_charges} клева")
        if self.player.beluga_charges > 0:
            print(f"✨ Beluga: еще {self.player.beluga_charges} клева")

        if self.current_water:
            print(
                f"Водоём: {self.current_water} (Рыба: {', '.join(self.lakes[self.current_water].get_all_fish_names())})")
        else:
            print("Водоём: не выбран")

        last = self.player.get_last_catch_descriptions()
        if last:
            print(f"Улов: {', '.join(last)}")

    def show_prices(self):
        print("\n--- ЦЕНЫ НА РЫБУ ---")
        for lake in self.lakes.values():
            for f in lake._fish_list:
                print(f"  {f.name}: {f.get_value()} монет")

    def change_gear(self):
        print(f"Доступные снасти: {', '.join(self.player.get_available_rods())}")
        choice = input("Выберите снасть: ").strip().lower()
        if self.player.equip_rod(choice):
            print(f"Вы экипировали: {choice}.")
        else:
            print("У вас нет такой снасти.")

    def _process_event(self, event, bait):
        loot_bonus = 10 if bait == "мушка" else 0

        if event <= 2:
            self.player.add_money(1000)
            print("🌟 НЕВЕРОЯТНАЯ УДАЧА! Вы выловили сундук с 1000 монет!")
            return False
        elif event <= 7 + loot_bonus:
            self.player.add_luck(3)
            print("✨ Вы нашли Russki Ice! Удача активирована на 3 клева.")
            return False
        elif event <= 14 - loot_bonus:
            print("Сегодня рыба не клюёт.")
            return False
        elif event <= 17:
            lost = self.player.stats["total"]
            self.player.clear_caught()
            print(f"💀 Чайки перевернули ведро и утащили весь улов.")
            return False
        return True

    def _catch_fish(self, bait):
        rod = self.player.get_equipped_rod()
        lake = self.lakes[self.current_water]

        if self.player.consume_beluga():
            print("✨ Эффект Beluga!")
            for f_obj in lake._fish_list:
                if f_obj.name in ("щука", "золотая рыбка"):
                    self.player.catch(f_obj)
                    print(f"Beluga принесла: {f_obj}")

        if rod.name == "сеть":
            num = random.randint(2, 3)
            for _ in range(num):
                self.player.catch(random.choice(lake.get_normal_fish()))
            print(f"Сеть принесла улов из {num} рыб!")
        else:
            chance = rod.bonus + (0.10 if bait == "блесна" else 0.0)
            if self.player.consume_luck():
                chance *= 2
                print("✨ Эффект Russki Ice: шанс редкой рыбы удвоен!")

            if random.random() < chance:
                rare_pool = lake.get_rare_fish()
                if rare_pool:
                    fish = random.choice(rare_pool)
                    self.player.catch(fish)
                    print(f"Невероятная удача! Вы поймали: {fish}")
            else:
                fish = random.choice(lake.get_normal_fish())
                self.player.catch(fish)
                print(f"Вы поймали: {fish}")

    def cast(self, bait):
        if not self.current_water:
            print("Сначала выберите водоём.")
            return

        if not self.player.use_bait(bait):
            print(f"Приманки «{bait}» нет в запасе.")
            return

        print(f"Вы забросили {self.player.get_equipped_rod()} с приманкой «{bait}».")
        event = random.randint(1, 100)

        if self._process_event(event, bait):
            print("Хороший клёв!")
            self._catch_fish(bait)
            print(f"Ваш улов: {', '.join(self.player.get_last_catch_descriptions())}.")

    def run(self):
        print("Добро пожаловать на рыбалку (ООП версия)!")
        self.show_help()

        while True:
            command = input("\nВведите команду: ").strip().lower()

            if command in self.lakes:
                self.current_water = command
                print(f"Вы выбрали водоём: {command}.")
                if command == "река" and random.random() < 0.30:
                    print(f"\n(Шёпот ветра) {self.river_quote}\n")
                elif command == "озеро" and random.random() < 0.10:
                    print(
                        "\n(Вы заметили странного человека со светлыми волосами в латексных штанах, интересно, что он тут забыл?)\n")

            elif command == "снасть":
                self.change_gear()
            elif command == "магазин":
                self.open_shop()
            elif command == "ловить":
                if not self.current_water:
                    print("Сначала выберите водоём.")
                    continue
                bait = input("Приманка (червяк, мушка, блесна): ").strip().lower()
                self.cast(bait)
            elif command == "статус":
                self.status()
            elif command == "продать":
                earned, sold = self.player.sell()
                if earned > 0:
                    print("--- ПРОДАЖА ---")
                    for f in sold:
                        print(f"  {f} -> {f.get_value()} монет")
                    print(f"Вы продали улов за {earned} монет. Теперь у вас {self.player.money} монет.")
                else:
                    print("Рыбы для продажи нет.")
            elif command == "цены":
                self.show_prices()
            elif command in ("save", "сохранить"):
                try:
                    SaveManager.save(self.player, self.current_water, self.save_file)
                    print(f"Игра сохранена.")
                except Exception as e:
                    print(f"Ошибка сохранения: {e}")
            elif command in ("load", "загрузить"):
                try:
                    data = SaveManager.load(self.save_file)
                    self.player.load_state(data)
                    self.current_water = data["current_water"]
                    print("Игра успешно загружена.")
                except Exception as e:
                    print(f"Ошибка загрузки: {e}")
            elif command == "помощь":
                self.show_help()
            elif command == "выход":
                print("Игра завершена.")
                break
            else:
                print("Неизвестная команда.")