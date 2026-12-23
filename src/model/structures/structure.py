from abc import ABC
from typing import Tuple

class Structure(ABC):

	def __init__(self, cost: int, pos: Tuple[int, int]) -> None:
		self.cost = cost
		self.pos = pos

	def get_cost(self) -> int:
		return self.cost

	def get_pos(self) -> Tuple[int, int]:
		return self.pos

	def set_pos(self, pos: Tuple[int, int]) -> None:
		self.pos = pos
