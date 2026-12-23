from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Final

from src.model.state.state import StateEnemy
from .game_enemy_observer import GameEnemyObserver
from src.model.state.state_observer import StateObserver
from src.model.state.neutral_state import NeutralState
from src.model.state.burnt_state import BurntState
from src.model.state.poisoned_state import PoisonedState

class GameEnemy(ABC):
    def __init__(self, hp: int, ap: int,pos: tuple[int,int]) -> None:
        self._hp = hp
        self._ap = ap
        self._state: StateEnemy = NeutralState()
        self._immunity = None
        self._pos = pos
        self._observers: list[GameEnemyObserver] = []

    def applyDamage(self,damage: int) :
        self._hp -= damage
        if self._hp <= 0:
            self.notifyEnemyDied()
        return

    def setState(self,state: StateEnemy) -> bool:
        if self._immunity is not None and type(state) == type(self._immunity):
            return False
        self._state = state
        return True

    def getHp(self) -> int:
        return self._hp

    def getAp(self) -> int:
        return self._ap
    
    def getState(self) -> StateEnemy:
        return self._state
    
    def getPos(self) -> tuple[int,int]:
        return self._pos
    
    def setPos(self, pos: tuple[int,int]) -> None:
        self._pos = pos
        return
    
    def getImmunity(self) :
        return self._immunity

    def update(self) :
        self._state.update()
        return
    
    def addObserver(self,o: GameEnemyObserver) :
        self._observers.append(o)
        return
    
    def notifyEnemyDied(self) :
        for observer in self._observers :
            observer.enemyDied(self)
        return
    
    def stateFinished(self) :
        self._state = NeutralState()
        return