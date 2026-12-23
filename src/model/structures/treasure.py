from typing import Optional, Tuple
from .structure import Structure


class Treasure(Structure):
	def __init__(self, *, pos: Tuple[int, int]) -> None:
		super().__init__(cost=0, pos=pos)
