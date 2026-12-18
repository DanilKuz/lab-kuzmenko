import pytest
import random
from game import Game


def test_rare_fish_not_in_normal_catch(monkeypatch):
    game = Game()
    game.current_water = "озеро"

    monkeypatch.setattr(random, "choice", lambda x: x[0])

    game.player.equip_rod("обычная удочка")

    for _ in range(10):
        game._catch_fish("червяк")
        for fish in game.player._last_catch:
            assert not fish.rare, "Редкая рыба попалась на обычную удочку!"

        game.player._last_catch.clear()

    game.player.add_rod("спиннинг")
    game.player.equip_rod("спиннинг")

    monkeypatch.setattr(random, "random", lambda: 0.1)

    game._catch_fish("блесна")

    assert len(game.player._last_catch) > 0
    assert game.player._last_catch[0].rare, "Спиннинг не поймал редкую рыбу!"