from __future__ import annotations

from typing import Any

from .game_enemy import GameEnemy
from src.model.state import NeutralState, PoisonedState


class ZombieCatEnemy(GameEnemy):
    def __init__(self, hp: int, ap: int,pos:tuple[int,int]) -> None:
        super().__init__(hp,ap,pos)
        self._immunity = PoisonedState()