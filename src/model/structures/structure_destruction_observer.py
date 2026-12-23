from typing import Protocol, TYPE_CHECKING

if TYPE_CHECKING:
	from .structure import Structure


class StructureDestructionObserver(Protocol):
	
	def structure_destroyed(self, struct: "Structure") -> None:
		...
