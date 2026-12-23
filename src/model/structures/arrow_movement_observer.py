from typing import Protocol, Tuple, TYPE_CHECKING

if TYPE_CHECKING:
    from .arrow_moving_trap import ArrowMovingTrap

class ArrowMovementObserver(Protocol):
    """Observer notified when an arrow wants to move"""
    
    def arrow_wants_to_move(self, arrow: "ArrowMovingTrap", new_pos: Tuple[int, int]) -> None:
        """
        Called when an arrow wants to move to a new position.
        The observer decides whether to move the arrow or destroy it.
        """
        ...
