import pytest

from src.model.structures import (
	ArrowGenerator,
	ArrowMovingTrap,
	BasicWall,
	FireTrap,
	PoisonTrap,
	ReinforcedWall,
	Trap,
	Treasure,
)
from src.model.state import BurntState, PoisonedState, NeutralState


def test_fire_trap_defaults() -> None:
	trap = FireTrap(pos=(0, 0))
	assert trap.get_damage() == 20
	assert isinstance(trap.get_state(), BurntState)
	assert trap.cooldown == 0
	assert trap.get_cost() == 50
	assert trap.is_ready() is True

	trap.reset_cooldown()
	assert trap.cooldown_counter == 0
	assert trap.is_ready() is True


def test_poison_trap_cooldown() -> None:
	trap = PoisonTrap(pos=(1, 1))
	trap.reset_cooldown()
	assert trap.cooldown_counter == 0
	trap.update_cooldown()
	assert trap.is_ready() is True
	assert isinstance(trap.get_state(), PoisonedState)


def test_arrow_moving_trap_defaults() -> None:
	trap = ArrowMovingTrap(pos=(2, 2))
	assert trap.cooldown == 0
	trap.reset_cooldown()
	assert trap.cooldown_counter == 0
	assert trap.is_ready() is True
	assert trap.get_direction() == "up"
	assert trap.get_range() == 3


def test_arrow_moving_trap_direction_and_range() -> None:
	trap = ArrowMovingTrap(direction="right", range=2, pos=(3, 3))
	assert trap.get_direction() == "right"
	assert trap.get_range() == 2


def test_arrow_moving_trap_invalid_direction() -> None:
	with pytest.raises(ValueError):
		ArrowMovingTrap(direction="diagonal", range=3, pos=(4, 4))


def test_arrow_moving_trap_set_state() -> None:
	arrow = ArrowMovingTrap(pos=(5, 5))
	assert arrow.get_state() is None

	burnt = BurntState()
	arrow.set_state(burnt)
	assert arrow.get_state() is burnt

	poison = PoisonedState()
	arrow.set_state(poison)
	assert arrow.get_state() is poison


def test_generic_trap_cooldown_flow() -> None:
	neutral = NeutralState()
	trap = Trap(damage=10, state=neutral, cooldown=3, cost=5, pos=(6, 6))
	assert trap.is_ready() is True
	trap.reset_cooldown()
	assert trap.cooldown_counter == 3
	for _ in range(3):
		trap.update_cooldown()
	assert trap.is_ready() is True


def test_basic_wall_damage_and_destroy() -> None:
	wall = BasicWall(pos=(7, 7))
	assert wall.hp == 50
	remaining = wall.apply_damage(20)
	assert remaining == 30
	assert wall.is_destroyed() is False

	remaining = wall.apply_damage(40)
	assert remaining == 0
	assert wall.is_destroyed() is True


def test_reinforced_wall_negative_damage_no_effect() -> None:
	wall = ReinforcedWall(pos=(8, 8))
	before = wall.hp
	wall.apply_damage(-10)
	assert wall.hp == before


def test_basic_wall_get_hp_and_max_hp() -> None:
	wall = BasicWall(pos=(10, 10))
	assert wall.get_hp() == 50
	assert wall.get_max_hp() == 50
	
	wall.apply_damage(20)
	assert wall.get_hp() == 30
	assert wall.get_max_hp() == 50


def test_reinforced_wall_get_hp_and_max_hp() -> None:
	wall = ReinforcedWall(pos=(11, 11))
	assert wall.get_hp() == 100
	assert wall.get_max_hp() == 100
	
	wall.apply_damage(60)
	assert wall.get_hp() == 40
	assert wall.get_max_hp() == 100


def test_arrow_generator_spawns_and_notifies() -> None:
	class Observer:
		def __init__(self) -> None:
			self.received = []

		def shoot_arrow(self, arrow: ArrowMovingTrap) -> None:
			self.received.append(arrow)

	observer = Observer()
	ag = ArrowGenerator(direction="left", range=2, pos=(9, 9))
	ag.add_observer(observer)

	arrow = ag.spawn_arrows()

	assert arrow.get_direction() == "left"
	assert arrow.get_range() == 2
	assert observer.received and observer.received[0] is arrow
	assert ag.cooldown_counter == ag.cooldown


def test_treasure_creation() -> None:
	treasure = Treasure(pos=(10, 10))
	assert treasure.get_cost() == 0
	assert treasure.get_pos() == (10, 10)

	treasure_with_pos = Treasure(pos=(15, 15))
	assert treasure_with_pos.get_pos() == (15, 15)


def test_arrow_moving_trap_update_moves_and_decrements_range() -> None:
	"""Test that update moves the arrow and decrements range"""
	arrow = ArrowMovingTrap(direction="up", range=3, pos=(5, 5))
	
	# Mock movement observer that allows movement
	class MockMovementObserver:
		def arrow_wants_to_move(self, arrow, new_pos):
			arrow.pos = new_pos  # Simuler le Dungeon qui déplace la flèche
	
	arrow.add_movement_observer(MockMovementObserver())
	
	# First update
	arrow.update()
	assert arrow.get_pos() == (5, 4), "Arrow should move up (y-1)"
	assert arrow.get_range() == 2, "Range should decrement to 2"
	
	# Second update
	arrow.update()
	assert arrow.get_pos() == (5, 3), "Arrow should move up again"
	assert arrow.get_range() == 1, "Range should decrement to 1"


def test_arrow_moving_trap_update_all_directions() -> None:
	"""Test that update moves correctly in all directions"""
	
	class MockMovementObserver:
		def arrow_wants_to_move(self, arrow, new_pos):
			arrow.pos = new_pos
	
	# Test up
	arrow_up = ArrowMovingTrap(direction="up", range=2, pos=(5, 5))
	arrow_up.add_movement_observer(MockMovementObserver())
	arrow_up.update()
	assert arrow_up.get_pos() == (5, 4)
	
	# Test down
	arrow_down = ArrowMovingTrap(direction="down", range=2, pos=(5, 5))
	arrow_down.add_movement_observer(MockMovementObserver())
	arrow_down.update()
	assert arrow_down.get_pos() == (5, 6)
	
	# Test left
	arrow_left = ArrowMovingTrap(direction="left", range=2, pos=(5, 5))
	arrow_left.add_movement_observer(MockMovementObserver())
	arrow_left.update()
	assert arrow_left.get_pos() == (4, 5)
	
	# Test right
	arrow_right = ArrowMovingTrap(direction="right", range=2, pos=(5, 5))
	arrow_right.add_movement_observer(MockMovementObserver())
	arrow_right.update()
	assert arrow_right.get_pos() == (6, 5)


def test_arrow_moving_trap_destroys_at_zero_range() -> None:
	"""Test that arrow notifies observers when range reaches 0"""
	arrow = ArrowMovingTrap(direction="up", range=1, pos=(5, 5))
	
	destroyed_arrows = []
	
	class MockObserver:
		def structure_destroyed(self, structure):
			destroyed_arrows.append(structure)
	
	observer = MockObserver()
	arrow.add_destruction_observer(observer)
	
	# Update should decrement range to 0 and trigger destruction immediately
	# No movement should happen
	arrow.update()
	assert arrow.get_range() == 0
	assert len(destroyed_arrows) == 1, "Observer should be notified of destruction"
	assert destroyed_arrows[0] is arrow, "The destroyed arrow should be passed to observer"
	assert arrow.get_pos() == (5, 5), "Arrow should not move when range is 0"


def test_arrow_moving_trap_destroys_when_out_of_bounds() -> None:
	"""Test that arrow is destroyed when it goes out of bounds (with movement observer)"""
	destroyed_arrows = []
	
	class MockDestructionObserver:
		def structure_destroyed(self, structure):
			destroyed_arrows.append(structure)
	
	class MockMovementObserver:
		def arrow_wants_to_move(self, arrow, new_pos):
			# Simuler le Dungeon: vérifier les limites et détruire si hors limites
			x, y = new_pos
			if not (0 <= x < 32 and 0 <= y < 32):
				arrow.notify_structure_destroyed()
			else:
				arrow.pos = new_pos
	
	movement_observer = MockMovementObserver()
	
	# Test going out on the left
	arrow_left = ArrowMovingTrap(direction="left", range=5, pos=(0, 5))
	arrow_left.add_destruction_observer(MockDestructionObserver())
	arrow_left.add_movement_observer(movement_observer)
	arrow_left.update()
	assert len(destroyed_arrows) == 1, "Arrow going left out of bounds should be destroyed"
	
	# Test going out on the top
	destroyed_arrows.clear()
	arrow_up = ArrowMovingTrap(direction="up", range=5, pos=(5, 0))
	arrow_up.add_destruction_observer(MockDestructionObserver())
	arrow_up.add_movement_observer(movement_observer)
	arrow_up.update()
	assert len(destroyed_arrows) == 1, "Arrow going up out of bounds should be destroyed"
	
	# Test going out on the right (grid is 32x32)
	destroyed_arrows.clear()
	arrow_right = ArrowMovingTrap(direction="right", range=5, pos=(31, 5))
	arrow_right.add_destruction_observer(MockDestructionObserver())
	arrow_right.add_movement_observer(movement_observer)
	arrow_right.update()
	assert len(destroyed_arrows) == 1, "Arrow going right out of bounds should be destroyed"
	
	# Test going out on the bottom
	destroyed_arrows.clear()
	arrow_down = ArrowMovingTrap(direction="down", range=5, pos=(5, 31))
	arrow_down.add_destruction_observer(MockDestructionObserver())
	arrow_down.add_movement_observer(movement_observer)
	arrow_down.update()
	assert len(destroyed_arrows) == 1, "Arrow going down out of bounds should be destroyed"


def test_arrow_moving_trap_position_unchanged_when_out_of_bounds() -> None:
	"""Test that arrow position is not updated when going out of bounds"""
	arrow = ArrowMovingTrap(direction="left", range=5, pos=(0, 5))
	
	class MockDestructionObserver:
		def structure_destroyed(self, structure):
			pass
	
	class MockMovementObserver:
		def arrow_wants_to_move(self, arrow, new_pos):
			x, y = new_pos
			if not (0 <= x < 32 and 0 <= y < 32):
				arrow.notify_structure_destroyed()
			else:
				arrow.pos = new_pos
	
	arrow.add_destruction_observer(MockDestructionObserver())
	arrow.add_movement_observer(MockMovementObserver())
	initial_pos = arrow.get_pos()
	arrow.update()
	
	# Position should remain the same (not moved to negative)
	assert arrow.get_pos() == initial_pos, "Position should not be updated when going out of bounds"


def test_arrow_moving_trap_destroyed_when_hitting_wall() -> None:
	"""Test that arrow is destroyed when movement observer detects wall (simulating Dungeon behavior)"""
	arrow = ArrowMovingTrap(direction="up", range=5, pos=(5, 5))
	
	destroyed_arrows = []
	
	class MockDestructionObserver:
		def structure_destroyed(self, structure):
			destroyed_arrows.append(structure)
	
	class MockMovementObserver:
		def arrow_wants_to_move(self, arrow, new_pos):
			# Simuler le Dungeon: un mur à la position (5, 4)
			if new_pos == (5, 4):
				arrow.notify_structure_destroyed()
			else:
				arrow.pos = new_pos
	
	arrow.add_destruction_observer(MockDestructionObserver())
	arrow.add_movement_observer(MockMovementObserver())
	
	# Arrow should try to move to (5, 4) and be destroyed by the observer
	arrow.update()
	
	assert len(destroyed_arrows) == 1, "Arrow should be destroyed when hitting wall"
	assert arrow.get_pos() == (5, 5), "Position should not change when destroyed"

