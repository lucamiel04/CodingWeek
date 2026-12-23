from typing import List, Optional, Tuple
from src.model.structures.treasure import Treasure
from .structures import Structure, Wall, ArrowMovingTrap, Trap, ArrowGeneratorObserver, StructureDestructionObserver, ArrowGenerator
from .state.neutral_state import NeutralState


class Dungeon(ArrowGeneratorObserver, StructureDestructionObserver):
	def __init__(self, width: int = 15, length: int = 15) -> None:
		self._width = width
		self._length = length
		self._structures: List[Structure] = []

	def getWidth(self) -> int:
		return self._width
	
	def getLength(self) -> int:
		return self._length
	
	def getStructures(self) -> list[Structure]:
		return self._structures

	def getGridDimensions(self) -> tuple[int,int] :
		return (self._width,self._length)

	def _in_bounds(self, pos: Tuple[int, int]) -> bool:
		x, y = pos
		return 0 <= x < self._width and 0 <= y < self._length

	def _find_by_pos(self, pos: Tuple[int, int]) -> List[Structure]:
		found: List[Structure] = []
		for s in self._structures:
			if s.get_pos() == pos:
				found.append(s)
		return found

	def isEmpty(self, pos: Tuple[int, int]) -> bool:
		if not self._in_bounds(pos):
			return False
		return len(self._find_by_pos(pos)) == 0

	def addStructure(self, s: Structure) -> bool:
		pos = s.get_pos()
		if pos is None or not self._in_bounds(pos):
			return False
		if not self.isEmpty(pos):
			return False
		
		if isinstance(s, Wall):
			s.add_destruction_observer(self)
			
		if isinstance(s, ArrowGenerator):
			s.add_observer(self)
			
		self._structures.append(s)
		return True

	def deleteStructure(self, pos: Tuple[int, int]) -> bool:
		found = self._find_by_pos(pos)
		if not found:
			return False
		self._structures.remove(found[0])
		return True
	
	def isTreasurePlaced(self) -> bool:
		for s in self._structures:
			if isinstance(s, Treasure):
				return True
		return False

	def repairWall(self, pos: Tuple[int, int]) -> bool:
		found = self._find_by_pos(pos)
		if not found:
			return False
		wall = next((w for w in found if isinstance(w, Wall)), None)
		if wall is None:
			return False
		wall.hp = wall.get_max_hp()
		return True

	def getStruct(self, pos: Tuple[int, int]) -> List[Structure]:
		if not self._in_bounds(pos):
			return []
		return self._find_by_pos(pos)

	def updateStructure(self) -> None:
		for s in list(self._structures):
			update = getattr(s, "update", None)
			if callable(update):
				update()

	def shoot_arrow(self, arrow: ArrowMovingTrap) -> None:
		pos = arrow.get_pos() if hasattr(arrow, "get_pos") else None
		if pos is None or not self._in_bounds(pos):
			return
		
		# Vérifier s'il y a un mur à la position de spawn
		structures_at_pos = self._find_by_pos(pos)
		for struct in structures_at_pos:
			if isinstance(struct, Wall):
				return  # Ne pas créer la flèche si elle spawn sur un mur
		
		# Vérifier s'il y a un piège et appliquer son état à la flèche (sauf si NeutralState)
		for struct in structures_at_pos:
			if isinstance(struct, Trap) and hasattr(struct, 'state') and struct.state is not None:
				if not isinstance(struct.state, NeutralState):
					arrow.set_state(struct.state)
					break
		
		arrow.add_movement_observer(self)
		arrow.add_destruction_observer(self)
		self._structures.append(arrow)
	
	def arrow_wants_to_move(self, arrow: ArrowMovingTrap, new_pos: Tuple[int, int]) -> None:
		"""
		Called when an arrow wants to move. Decides whether to move the arrow or destroy it.
		Checks if new position is in bounds and if there's a wall there.
		"""
		# Vérifier si hors limites
		if not self._in_bounds(new_pos):
			arrow.notify_structure_destroyed()
			return
		
		# Vérifier s'il y a un mur à cette position
		structures_at_pos = self._find_by_pos(new_pos)
		for struct in structures_at_pos:
			if isinstance(struct, Wall):
				arrow.notify_structure_destroyed()
				return
		
		# Position valide, déplacer la flèche
		arrow.set_pos(new_pos)
		
		# Vérifier s'il y a un piège et appliquer son état à la flèche (sauf si NeutralState)
		for struct in structures_at_pos:
			if isinstance(struct, Trap) and hasattr(struct, 'state') and struct.state is not None:
				if not isinstance(struct.state, NeutralState):
					arrow.set_state(struct.state)
					break
	
	def structure_destroyed(self, struct: Structure) -> None:
		"""Called when a structure is destroyed. Remove it from the dungeon."""
		if struct in self._structures:
			self._structures.remove(struct)

	def getGrid(self) -> List[Structure]:
		return self._structures
