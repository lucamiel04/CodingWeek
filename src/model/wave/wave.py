from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Final

from src.model.game_enemy.game_enemy import GameEnemy
from src.model.dungeon import Dungeon
from src.model.ia_strategy.ia_strategy import IaStrategy
from src.model.game_enemy.zombie_cat_enemy import ZombieCatEnemy
from src.model.enemy_creator.cat_creator import CatCreator
from src.model.enemy_creator.zombie_cat_creator import ZombieCatCreator
from src.model.enemy_creator.fire_cat_creator import FireCatCreator

class Wave:
    def __init__(self, strategy: IaStrategy, nb_wave: int,enemy_spawners:list[tuple[int,int]]) -> None:
        self._strategy = strategy
        self._nb_wave = nb_wave
        self._enemies: list[GameEnemy] = []
        self.createWave(enemy_spawners)
        return

    def getEnemies(self,num_updates:int) -> list[GameEnemy]:
        return self._enemies[0:max(1,num_updates//3)]
    
    def enemyDied(self, enemy: GameEnemy) :
        self._enemies.remove(enemy)
        return
    
    def createWave(self,enemy_spawners: list[tuple[int,int]]) :
        catCreator = CatCreator(self._nb_wave)
        zombieCatCreator = ZombieCatCreator(self._nb_wave)
        fireCatCreator = FireCatCreator(self._nb_wave)
        for enemy_spawner in enemy_spawners :
            if self._nb_wave < 3 : 
                for _ in range(5+2*self._nb_wave) :
                    enemy = catCreator.create(enemy_spawner)
                    enemy.addObserver(self)
                    self._enemies.append(enemy)
            elif self._nb_wave < 6 :
                for _ in range(3+2*self._nb_wave) :
                    enemy = catCreator.create(enemy_spawner)
                    enemy.addObserver(self)
                    self._enemies.append(enemy)
                for _ in range(self._nb_wave) :
                    enemy = zombieCatCreator.create(enemy_spawner)
                    enemy.addObserver(self)
                    self._enemies.append(enemy)
            else :
                for _ in range(2+self._nb_wave) :
                    enemy = catCreator.create(enemy_spawner)
                    enemy.addObserver(self)
                    self._enemies.append(enemy)
                for _ in range(self._nb_wave) :
                    enemy = zombieCatCreator.create(enemy_spawner)
                    enemy.addObserver(self)
                    self._enemies.append(enemy)
                for _ in range(self._nb_wave//2) :
                    enemy = fireCatCreator.create(enemy_spawner)
                    enemy.addObserver(self)
                    self._enemies.append(enemy)

    def clearWave(self) :
        self._enemies.clear()
        return