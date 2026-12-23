import time
from unittest.mock import Mock

from src.model.game_manager import GameManager
from src.model.structures.basic_wall import BasicWall
from src.model.structures.poison_trap import PoisonTrap
from src.model.structures.treasure import Treasure
from src.model.dungeon import Dungeon
from src.model.ia_strategy.ia_strategy import IaStrategy
from src.model.game_enemy.game_enemy import GameEnemy


class DummyStrategy(IaStrategy):
	def __init__(self, next_pos):
		self._next_pos = next_pos

	def next_pos(self, e: GameEnemy, d: Dungeon):
		return self._next_pos

	def get_difficulty_coefficient(self) -> float:
		return 1.0


class DummyEnemy(GameEnemy):
	def __init__(self, hp=50, ap=10, pos=(0, 0)):
		super().__init__(hp, ap, pos)


class DummyWave:
	def __init__(self, enemies):
		self._enemies = enemies

	def getEnemies(self, num_updates=0):
		return self._enemies

	def clearWave(self):
		self._enemies.clear()
def test_update_simulation_triggers_victory_when_no_enemies():
	gm = GameManager()
	observer = Mock()
	gm.addObserver(observer)
	gm._current_wave = DummyWave([])
	gm.updateSimulation()
	observer.update.assert_called_once_with(gm, 2)


def test_update_simulation_game_over_when_treasure_reached():
	gm = GameManager()
	observer = Mock()
	gm.addObserver(observer)
	gm._dungeon.addStructure(Treasure(pos=(1, 0)))

	enemy = DummyEnemy(pos=(0, 0))
	gm._current_wave = DummyWave([enemy])
	gm._strategy = DummyStrategy(next_pos=(1, 0))

	gm.updateSimulation()
	observer.update.assert_called_once_with(gm, 1)


def test_update_simulation_wall_blocks_and_takes_damage():
	gm = GameManager()
	wall = BasicWall(pos=(1, 0))
	gm._dungeon.addStructure(wall)

	enemy = DummyEnemy(pos=(0, 0))
	gm._current_wave = DummyWave([enemy])
	gm._strategy = DummyStrategy(next_pos=(1, 0))

	hp_before = wall.get_hp()
	gm.updateSimulation()
	assert wall.get_hp() < hp_before


def test_update_simulation_trap_applies_damage_and_state():
	gm = GameManager()
	trap = PoisonTrap(pos=(1, 0))
	gm._dungeon.addStructure(trap)

	enemy = DummyEnemy(pos=(0, 0))
	gm._current_wave = DummyWave([enemy])
	gm._strategy = DummyStrategy(next_pos=(1, 0))

	gm.updateSimulation()
	assert enemy.getHp() < 50
	from src.model.state.poisoned_state import PoisonedState
	assert isinstance(enemy._state, PoisonedState)


def test_notify_observers_with_event():
	gm = GameManager()
	observer1 = Mock()
	observer2 = Mock()
	gm.addObserver(observer1)
	gm.addObserver(observer2)
	gm.notifyObservers(event=1)
	observer1.update.assert_called_once_with(gm, 1)
	observer2.update.assert_called_once_with(gm, 1)


def test_new_wave_increments_and_sets_strategy():
	gm = GameManager()
	initial_wave = gm._nb_wave
	strategy = DummyStrategy(next_pos=None)
	gm.newWave(strategy)
	assert gm._nb_wave == initial_wave + 1
	assert gm._strategy is strategy
	assert gm._current_wave is not None


def test_get_score_returns_current_score():
	gm = GameManager()
	gm._score = 42
	assert gm.getScore() == 42


def test_get_wave_number_returns_current_wave():
	gm = GameManager()
	gm._nb_wave = 5
	assert gm.getWaveNumber() == 5
