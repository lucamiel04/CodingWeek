from abc import ABC
from src.model.game_enemy.game_enemy import GameEnemy
from src.model.enemy_creator.enemy_creator import EnemyCreator
from src.model.state.state import StateEnemy
from src.model.game_enemy.cat_enemy import CatEnemy

class CatCreator(EnemyCreator, ABC):
    def __init__(self, nb_wave: int):
        super().__init__(nb_wave)
        self._hp = 10 + (nb_wave - 1) * 10
        self._ap = 5 + (nb_wave - 1) * 2
        

    def create(self,pos:tuple[int,int]) -> GameEnemy:
        cat = CatEnemy(self._hp,self._ap,pos)
        return cat
