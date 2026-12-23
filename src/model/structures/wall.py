from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
	from .structure_destruction_observer import StructureDestructionObserver

from .structure import Structure


class Wall(Structure):

	def __init__(self, *, hp: int, cost: int, pos: tuple[int, int]) -> None:
		super().__init__(cost, pos)
		self.hp = max(0, hp)
		self.max_hp = self.hp
		self.destruction_observers: List["StructureDestructionObserver"] = []

	def apply_damage(self, damage: int) -> int:
		self.hp = max(0, self.hp - max(0, damage))
		if self.is_destroyed():
			self.notify_structure_destroyed()
		return self.hp

	def get_max_hp(self) -> int:
		return self.max_hp

	def is_destroyed(self) -> bool:
		return self.hp == 0
	
	def add_destruction_observer(self, observer: "StructureDestructionObserver") -> None:
		"""Add an observer for structure destruction events."""
		self.destruction_observers.append(observer)
	
	def notify_structure_destroyed(self) -> None:
		"""Notify all observers that this structure has been destroyed."""
		for observer in list(self.destruction_observers):
			observer.structure_destroyed(self)

	def get_hp(self) -> int:
		return self.hp
