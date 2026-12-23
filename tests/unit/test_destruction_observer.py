import pytest
from src.model.structures import BasicWall, ArrowMovingTrap, StructureDestructionObserver, Structure
from src.model.dungeon import Dungeon


def test_wall_destruction_observer() -> None:
	"""Test that observers are notified when a wall is destroyed."""
	class MockObserver:
		def __init__(self) -> None:
			self.destroyed_structures = []
		
		def structure_destroyed(self, struct: Structure) -> None:
			self.destroyed_structures.append(struct)
	
	wall = BasicWall(pos=(0, 0))
	observer = MockObserver()
	wall.add_destruction_observer(observer)
	
	# Damage but don't destroy
	wall.apply_damage(30)
	assert len(observer.destroyed_structures) == 0
	
	# Destroy the wall
	wall.apply_damage(20)
	assert wall.is_destroyed()
	assert len(observer.destroyed_structures) == 1
	assert observer.destroyed_structures[0] is wall


def test_moving_trap_destruction_observer() -> None:
	"""Test that observers are notified when a moving trap is destroyed."""
	class MockObserver:
		def __init__(self) -> None:
			self.destroyed_structures = []
		
		def structure_destroyed(self, struct: Structure) -> None:
			self.destroyed_structures.append(struct)
	
	trap = ArrowMovingTrap(pos=(1, 1))
	observer = MockObserver()
	trap.add_destruction_observer(observer)
	
	# Notify destruction
	trap.notify_structure_destroyed()
	
	assert len(observer.destroyed_structures) == 1
	assert observer.destroyed_structures[0] is trap


def test_dungeon_removes_destroyed_structures() -> None:
	"""Test that Dungeon removes structures when notified of their destruction."""
	dungeon = Dungeon(width=5, length=5)
	wall = BasicWall(pos=(2, 2))
	
	# Add wall and register dungeon as observer
	dungeon.addStructure(wall)
	wall.add_destruction_observer(dungeon)
	
	assert len(dungeon.getStruct((2, 2))) == 1
	
	# Destroy the wall
	wall.apply_damage(50)
	
	# Wall should be automatically removed from dungeon
	assert len(dungeon.getStruct((2, 2))) == 0


def test_multiple_observers() -> None:
	"""Test that multiple observers can be registered and notified."""
	class Observer1:
		def __init__(self) -> None:
			self.called = False
		
		def structure_destroyed(self, struct: Structure) -> None:
			self.called = True
	
	class Observer2:
		def __init__(self) -> None:
			self.count = 0
		
		def structure_destroyed(self, struct: Structure) -> None:
			self.count += 1
	
	wall = BasicWall(pos=(3, 3))
	obs1 = Observer1()
	obs2 = Observer2()
	
	wall.add_destruction_observer(obs1)
	wall.add_destruction_observer(obs2)
	
	wall.apply_damage(50)
	
	assert obs1.called is True
	assert obs2.count == 1
