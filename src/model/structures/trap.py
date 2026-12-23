from typing import Optional, Tuple, TYPE_CHECKING

if TYPE_CHECKING:
	from ..state import StateEnemy

from .structure import Structure


class Trap(Structure):

	def __init__(
		self,
		*,
		damage: int,
		state: Optional["StateEnemy"],
		cooldown: int,
		cost: int,
		pos: Tuple[int, int],
	) -> None:
		super().__init__(cost, pos)
		self.damage = damage
		self.state = state
		self.cooldown = max(0, cooldown)
		self.cooldown_counter = 0

	def get_damage(self) -> int:
		return self.damage

	def get_state(self) -> Optional["StateEnemy"]:
		return self.state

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
