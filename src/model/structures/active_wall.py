from typing import Tuple
from .wall import Wall


class ActiveWall(Wall):

	def __init__(self, *, hp: int, cost: int, cooldown: int, pos: Tuple[int, int]) -> None:
		super().__init__(hp=hp, cost=cost, pos=pos)
		self.cooldown = max(0, cooldown)
		self.cooldown_counter = 0

	def is_ready(self) -> bool:
		return self.cooldown_counter == 0

	def update_cooldown(self) -> None:
		if self.cooldown_counter > 0:
			self.cooldown_counter -= 1

	def reset_cooldown(self) -> None:
		if self.cooldown:
			self.cooldown_counter = self.cooldown

	def update(self) -> None:
		self.update_cooldown()
