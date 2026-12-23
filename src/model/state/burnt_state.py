from __future__ import annotations

from typing import Any

from .state import StateEnemy


class BurntState(StateEnemy):
    def __init__(self) -> None:
        super().__init__()
        self._duration = 3
        self._damage = 5
