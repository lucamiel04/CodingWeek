from abc import ABC, abstractmethod

from src.model.game_enemy.game_enemy import GameEnemy
from src.model.dungeon import Dungeon

class IaStrategy(ABC):
    @abstractmethod
    def next_pos(self,e: GameEnemy, d: Dungeon) -> tuple:
        pass
    @abstractmethod
    def get_difficulty_coefficient(self) -> float:
        pass