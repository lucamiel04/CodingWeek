from typing import Protocol

class StateObserver(Protocol):
    def stateFinished(self) -> None: ...
