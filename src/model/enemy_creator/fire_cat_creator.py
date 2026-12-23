from abc import ABC
from src.model.game_enemy.game_enemy import GameEnemy
from src.model.enemy_creator.enemy_creator import EnemyCreator
from src.model.state.state import StateEnemy
from src.model.game_enemy.fire_cat_enemy import FireCatEnemy

class FireCatCreator(EnemyCreator, ABC):
    def __init__(self, nb_wave: int):
        super().__init__(nb_wave)
        self._hp = 50 + (nb_wave - 1) * 10
        self._ap = 5 + (nb_wave - 1) * 2

    def create(self,pos:tuple[int,int]) -> GameEnemy:
        cat = FireCatEnemy(self._hp,self._ap,pos)
        return cat