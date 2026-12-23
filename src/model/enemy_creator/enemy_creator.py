from abc import ABC, abstractmethod

from src.model.game_enemy.game_enemy import GameEnemy

class EnemyCreator(ABC):
    def __init__(self, nb_wave: int) :
        self._nb_wave = nb_wave
        pass

    @abstractmethod
    def create(self,pos:tuple[int,int]) -> GameEnemy:
        pass