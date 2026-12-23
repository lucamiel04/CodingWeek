from typing import Optional, Tuple, TYPE_CHECKING, List

if TYPE_CHECKING:
	from ..state import StateEnemy
	from .arrow_movement_observer import ArrowMovementObserver

from .moving_trap import MovingTrap


class ArrowMovingTrap(MovingTrap):

	def __init__(self, *, direction: str = "up", range: int = 3, pos: Tuple[int, int]) -> None:
		super().__init__(damage=25, state=None, cooldown=0, cost=40, direction=direction, range=range, pos=pos)
		self.movement_observers: List["ArrowMovementObserver"] = []
	
	def add_movement_observer(self, observer: "ArrowMovementObserver") -> None:
		"""Add an observer for arrow movement"""
		self.movement_observers.append(observer)

	def set_state(self, state: Optional["StateEnemy"]) -> None:
		self.state = state
	
	def get_state(self) -> Optional["StateEnemy"]:
		return self.state

	def update(self) -> None:
		# Décrémenter la range d'abord
		self.range -= 1
		
		# Détruire la flèche si range atteint 0
		if self.range <= 0:
			self.notify_structure_destroyed()
			return
		
		# Calculer la nouvelle position
		x, y = self.pos
		
		if self.direction == "up":
			new_pos = (x, y - 1)
		elif self.direction == "down":
			new_pos = (x, y + 1)
		elif self.direction == "left":
			new_pos = (x - 1, y)
		elif self.direction == "right":
			new_pos = (x + 1, y)
		else:
			new_pos = self.pos
		
		# Notifier les observateurs avec la nouvelle position
		# L'observateur (Dungeon) décidera de déplacer ou détruire la flèche
		for observer in self.movement_observers:
			observer.arrow_wants_to_move(self, new_pos)

