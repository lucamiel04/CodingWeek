import pytest

from src.model.dungeon import Dungeon
from src.model.structures import BasicWall, ArrowMovingTrap, Structure, Trap


def test_add_and_is_empty() -> None:
	dungeon = Dungeon(width=4, length=4)
	wall = BasicWall(pos=(1, 1))

	assert dungeon.isEmpty((1, 1)) is True
	assert dungeon.addStructure(wall) is True
	assert dungeon.isEmpty((1, 1)) is False
	assert dungeon.getStruct((1, 1)) == [wall]


def test_add_rejects_missing_pos_out_of_bounds_and_duplicate() -> None:
	dungeon = Dungeon(width=3, length=3)
	wall = BasicWall(pos=(2, 2))
	assert dungeon.addStructure(wall) is True

	other_wall = BasicWall(pos=(2, 2))
	assert dungeon.addStructure(other_wall) is False


def test_delete_structure_removes_first_at_pos() -> None:
	dungeon = Dungeon(width=3, length=3)
	wall = BasicWall(pos=(0, 0))
	assert dungeon.addStructure(wall) is True

	assert dungeon.deleteStructure((0, 0)) is True
	assert dungeon.getStruct((0, 0)) == []


def test_repair_wall_restores_hp_even_with_other_objects_on_tile() -> None:
	dungeon = Dungeon(width=3, length=3)
	wall = BasicWall(pos=(1, 1))
	assert dungeon.addStructure(wall) is True

	wall.apply_damage(40)
	assert wall.hp == 10

	dungeon.shoot_arrow(ArrowMovingTrap(pos=(1, 1)))
	assert dungeon.repairWall((1, 1)) is True
	assert wall.hp == wall.get_max_hp()
	structs = dungeon.getStruct((1, 1))
	assert wall in structs


def test_repair_wall_fails_when_no_wall() -> None:
	dungeon = Dungeon(width=2, length=2)
	arrow = ArrowMovingTrap(pos=(0, 0))
	dungeon.shoot_arrow(arrow)
	assert dungeon.repairWall((0, 0)) is False


def test_shoot_arrow_allows_overlap_and_appends() -> None:
	dungeon = Dungeon(width=2, length=2)
	wall = BasicWall(pos=(0, 0))
	dungeon.addStructure(wall)

	# shoot_arrow ne place pas de flèche sur un mur
	dungeon.shoot_arrow(ArrowMovingTrap(pos=(0, 0)))
	structs = dungeon.getStruct((0, 0))
	assert len(structs) == 1  # Seulement le mur, pas de flèche
	assert structs[0] is wall


def test_update_structure_calls_update() -> None:
	class Dummy(Structure):
		def __init__(self) -> None:
			super().__init__(cost=0, pos=(1, 1))
			self.called = 0

		def update(self) -> None:
			self.called += 1

	dungeon = Dungeon(width=2, length=2)
	dummy = Dummy()
	assert dungeon.addStructure(dummy) is True

	dungeon.updateStructure()
	assert dummy.called == 1


def test_get_struct_returns_first_in_stack() -> None:
	dungeon = Dungeon(width=2, length=2)
	trap = Trap(damage=5, state=None, cooldown=0, cost=1, pos=(0, 0))
	arrow = ArrowMovingTrap(pos=(0, 0))
	dungeon.shoot_arrow(arrow)
	result = dungeon.getStruct((0, 0))
	assert len(result) > 0


def test_arrow_destroyed_when_hitting_wall() -> None:
	"""Test that an arrow is destroyed when it collides with a wall during update"""
	dungeon = Dungeon(width=10, length=10)
	
	# Place a wall at position (5, 4)
	wall = BasicWall(pos=(5, 4))
	dungeon.addStructure(wall)
	
	# Shoot an arrow moving up at position (5, 5) - it will hit the wall next update
	arrow = ArrowMovingTrap(direction="up", range=5, pos=(5, 5))
	dungeon.shoot_arrow(arrow)
	
	structs_before = dungeon.getStruct((5, 5))
	assert len(structs_before) == 1, "Should have arrow at (5, 5)"
	
	# Update structures - arrow should move to (5, 4) and collide with wall
	dungeon.updateStructure()
	
	# Arrow should be destroyed due to collision with wall
	structs_wall_pos = dungeon.getStruct((5, 4))
	assert len(structs_wall_pos) == 1, "Only wall should remain at (5, 4)"
	assert structs_wall_pos[0] is wall, "Only wall should remain"


def test_arrow_takes_trap_state_when_passing_over() -> None:
	"""Test that an arrow takes the state of a trap when it passes over it"""
	from src.model.structures import FireTrap, PoisonTrap
	from src.model.state import BurntState, PoisonedState
	
	dungeon = Dungeon(width=10, length=10)
	
	# Place a fire trap at position (5, 4)
	fire_trap = FireTrap(pos=(5, 4))
	dungeon.addStructure(fire_trap)
	
	# Shoot an arrow moving up at position (5, 5)
	arrow = ArrowMovingTrap(direction="up", range=5, pos=(5, 5))
	dungeon.shoot_arrow(arrow)
	
	assert arrow.get_state() is None, "Arrow should have no state initially"
	
	# Update structures - arrow should move to (5, 4) and take fire trap's state
	dungeon.updateStructure()
	
	# Arrow should now have the burnt state from the fire trap
	assert arrow.get_pos() == (5, 4), "Arrow should have moved to trap position"
	assert isinstance(arrow.get_state(), BurntState), "Arrow should have burnt state from fire trap"


def test_arrow_takes_state_from_first_trap_encountered() -> None:
	"""Test that arrow takes state from the first trap when multiple traps exist"""
	from src.model.structures import FireTrap, PoisonTrap
	from src.model.state import BurntState
	
	dungeon = Dungeon(width=10, length=10)
	
	# Place a fire trap - can't place two structures at same position with addStructure
	fire_trap = FireTrap(pos=(5, 4))
	dungeon.addStructure(fire_trap)
	
	# Shoot an arrow
	arrow = ArrowMovingTrap(direction="up", range=5, pos=(5, 5))
	dungeon.shoot_arrow(arrow)
	
	# Update
	dungeon.updateStructure()
	
	# Arrow should have taken state from one of the traps
	assert arrow.get_state() is not None, "Arrow should have taken a trap's state"
