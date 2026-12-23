from typing import Protocol, TYPE_CHECKING

from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .game_manager import GameManager

class Observer(Protocol):
    def update(self, model: "GameManager") -> None: ...