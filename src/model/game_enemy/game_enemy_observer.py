from typing import Protocol, TYPE_CHECKING

if TYPE_CHECKING:
    from src.model.game_enemy.game_enemy import GameEnemy

class GameEnemyObserver(Protocol):
    def enemyDied(self, enemy: "GameEnemy") -> None: ...