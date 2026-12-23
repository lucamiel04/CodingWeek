from __future__ import annotations

from typing import Any

from .state import StateEnemy


class PoisonedState(StateEnemy):
    def __init__(self) -> None:
        super().__init__()
        self._duration = 5
        self._damage = 3
