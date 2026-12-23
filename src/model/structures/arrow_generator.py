from typing import List, Optional, Protocol, Tuple
from .active_wall import ActiveWall
from .arrow_moving_trap import ArrowMovingTrap




class ArrowGeneratorObserver(Protocol):
	def shoot_arrow(self, arrow: ArrowMovingTrap) -> None:
		...


class ArrowGenerator(ActiveWall):

	VALID_DIRECTIONS = {"up", "down", "left", "right"}

	def __init__(
		self,
		*,
		hp: int = 80,
		cost: int = 70,
		cooldown: int = 2,
		direction: str = "up",
		range: int = 6,
		pos: Tuple[int, int],
	) -> None:
		if direction not in self.VALID_DIRECTIONS:
			raise ValueError(f"Invalid direction '{direction}' for ArrowGenerator")
		self.direction = direction
		self.range = max(1, range)
		self.observers: List[ArrowGeneratorObserver] = []
		super().__init__(hp=hp, cost=cost, cooldown=cooldown, pos=pos)

	def get_direction(self) -> str:
		return self.direction
	
	def setDirection(self, direction: str) -> None:
		if direction in self.VALID_DIRECTIONS:
			self.direction = direction
		return

	def add_observer(self, observer: ArrowGeneratorObserver) -> None:
		self.observers.append(observer)

	def notify_shoot_arrow(self, arrow: ArrowMovingTrap) -> None:
		for observer in list(self.observers):
			observer.shoot_arrow(arrow)

	def spawn_arrows(self) -> ArrowMovingTrap:
		arrow_range = self.range
		# Calculer la position de spawn une case plus loin dans la direction
		x, y = self.pos
		if self.direction == "up":
			spawn_pos = (x, y - 1)
		elif self.direction == "down":
			spawn_pos = (x, y + 1)
		elif self.direction == "left":
			spawn_pos = (x - 1, y)
		else:  # right
			spawn_pos = (x + 1, y)
		
		arrow = ArrowMovingTrap(direction=self.direction, range=arrow_range, pos=spawn_pos)
		self.notify_shoot_arrow(arrow)
		self.reset_cooldown()
		return arrow
	
	def update(self) -> None:
		if self.is_ready():
			self.spawn_arrows()
		else:
			self.update_cooldown()
