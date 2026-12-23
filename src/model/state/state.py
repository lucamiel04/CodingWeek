from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Final

from .state_observer import StateObserver

class StateEnemy(ABC):
    def __init__(self) -> None:
        self._damage: int = 0
        self._duration: int = 0
        self._observers: list[StateObserver] = []

    def getDamage(self) -> int:
        return self._damage
    
    def addObserver(self,o: StateObserver) :
        self._observers.append(o)
        return

    def notifyStateFinished(self) :
        for observer in self._observers : 
            observer.stateFinished()
        return

    def update(self) :
        if self._duration >= 0 :
            if self._duration == 0 :
                self.notifyStateFinished()
            else :
                self._duration -= 1
        return        
