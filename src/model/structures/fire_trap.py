from typing import Optional, Tuple
from .trap import Trap
from ..state import BurntState


class FireTrap(Trap):

	def __init__(self, *, pos: Tuple[int, int]) -> None:
		super().__init__(damage=20, state=BurntState(), cooldown=0, cost=50, pos=pos)
