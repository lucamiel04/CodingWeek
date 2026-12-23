from typing import List, Optional, Tuple, TYPE_CHECKING

if TYPE_CHECKING:
	from ..state import StateEnemy
	from .structure_destruction_observer import StructureDestructionObserver

from .trap import Trap


class MovingTrap(Trap):

	VALID_DIRECTIONS = {"up", "down", "left", "right"}

	def __init__(
		self,
		*,
		damage: int,
		state: Optional["StateEnemy"],
		cooldown: int,
		cost: int,
		direction: str = "up",
		range: int = 3,
		pos: Tuple[int, int],
	) -> None:
		if direction not in self.VALID_DIRECTIONS:
			raise ValueError(f"Invalid direction '{direction}' for MovingTrap")
		self.direction = direction
		self.range = max(1, range)
		self.destruction_observers: List["StructureDestructionObserver"] = []
		super().__init__(damage=damage, state=state, cooldown=cooldown, cost=cost, pos=pos)

	def get_direction(self) -> str:
		return self.direction

	def get_range(self) -> int:
		return self.range
	
	def add_destruction_observer(self, observer: "StructureDestructionObserver") -> None:
		"""Add an observer for structure destruction events."""
		self.destruction_observers.append(observer)
	
	def notify_structure_destroyed(self) -> None:
		"""Notify all observers that this structure has been destroyed."""
		for observer in list(self.destruction_observers):
			observer.structure_destroyed(self)
