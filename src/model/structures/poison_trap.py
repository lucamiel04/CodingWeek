from typing import Optional, Tuple
from .trap import Trap
from ..state import PoisonedState


class PoisonTrap(Trap):

	def __init__(self, *, pos: Tuple[int, int]) -> None:
		super().__init__(damage=15, state=PoisonedState(), cooldown=0, cost=60, pos=pos)
