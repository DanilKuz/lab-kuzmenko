import json
import pytest
from models import Player
from storage import SaveManager


@pytest.fixture
def player():
    p = Player()
    from models import Fish
    p.catch(Fish("тестовая", 10))
    return p


def test_save_and_load(tmp_path, player):
    filepath = tmp_path / "test_save.json"
    SaveManager.save(player, "озеро", filepath)

    data = SaveManager.load(filepath)
    assert data["money"] == 50
    assert data["current_water"] == "озеро"
    assert data["inventory"]["червяк"] == 3
    assert len(data["caught"]) == 1


def test_load_nonexistent_file(tmp_path):
    with pytest.raises(FileNotFoundError):
        SaveManager.load(tmp_path / "no_file.json")


def test_load_corrupt_file(tmp_path):
    filepath = tmp_path / "corrupt.json"
    with open(filepath, "w", encoding="utf-8") as f:
        f.write("Это не JSON")
    with pytest.raises(ValueError, match="Файл повреждён"):
        SaveManager.load(filepath)


def test_load_missing_keys(tmp_path):
    filepath = tmp_path / "missing.json"
    with open(filepath, "w", encoding="utf-8") as f:
        json.dump({"money": 100}, f)  # Не хватает ключей
    with pytest.raises(ValueError, match="Отсутствует обязательный ключ"):
        SaveManager.load(filepath)