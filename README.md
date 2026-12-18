# 🎣 Текстовая рыбалка

Консольная игра на Python с полным переходом на ООП. Игрок выбирает водоём,
ловит рыбу, продаёт улов, покупает приманки, снасти и эликсиры в магазине,
сохраняет прогресс в JSON.

---

## 📁 Структура проекта
├── main.py # Точка входа (запуск Game)
├── game.py # Класс Game: цикл, меню, магазин, события, пасхалки
├── models.py # Классы Fish, RareFish, Rod, Lake, Player, Shop
├── storage.py # SaveManager (JSON)
├── requirements.txt # Зависимости (pytest)
├── README.md
└── tests/
├── test_models.py # ООП: полиморфизм, инкапсуляция, catch/sell
├── test_storage.py # JSON, tmp_path, pytest.raises
└── test_generators.py # Генераторы и редкие рыбы
