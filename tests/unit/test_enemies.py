from src.model.game_enemy.game_enemy import GameEnemy
from src.model.game_enemy.cat_enemy import CatEnemy
from src.model.game_enemy.zombie_cat_enemy import ZombieCatEnemy
from src.model.game_enemy.fire_cat_enemy import FireCatEnemy
from src.model.state import BurntState, NeutralState, PoisonedState


class DummyEnemy(GameEnemy):
	def __init__(self) -> None:
		super().__init__(100, 10, (0, 0))
		self._state = NeutralState()


def test_enemy_creation() -> None:
	enemy = DummyEnemy()
	assert enemy.getHp() == 100
	assert enemy.getAp() == 10


def test_apply_damage() -> None:
	enemy = DummyEnemy()
	enemy.applyDamage(30)
	assert enemy.getHp() == 70
	enemy.applyDamage(50)
	assert enemy.getHp() == 20


def test_set_state() -> None:
	enemy = DummyEnemy()
	burnt = BurntState()
	result = enemy.setState(burnt)
	assert result is True
	assert enemy._state is burnt


def test_state_finished() -> None:
	enemy = DummyEnemy()
	burnt = BurntState()
	enemy.setState(burnt)
	enemy.stateFinished()
	assert isinstance(enemy._state, NeutralState)


def test_immunity_blocks_state() -> None:
	enemy = DummyEnemy()
	enemy._immunity = BurntState()
	burnt = BurntState()
	result = enemy.setState(burnt)
	assert result is False
	assert not isinstance(enemy._state, BurntState)


def test_observer_notification() -> None:
	class MockObserver:
		def __init__(self) -> None:
			self.notified = False
			self.dead_enemy = None
	
		def enemyDied(self, enemy) -> None:
			self.notified = True
			self.dead_enemy = enemy

	enemy = DummyEnemy()
	observer = MockObserver()
	enemy.addObserver(observer)
	enemy.notifyEnemyDied()
	assert observer.notified is True
	assert observer.dead_enemy is enemy


def test_cat_enemy_creation() -> None:
	cat = CatEnemy(50, 8, (0, 0))
	assert isinstance(cat, GameEnemy)
	assert cat.getHp() is not None


def test_zombie_cat_enemy_creation() -> None:
	zombie = ZombieCatEnemy(75, 12, (0, 0))
	assert isinstance(zombie, GameEnemy)
	assert zombie.getHp() is not None


def test_poison_cat_enemy_creation() -> None:
	fire_cat = FireCatEnemy(60, 10, (0, 0))
	assert isinstance(fire_cat, GameEnemy)
	assert fire_cat.getHp() is not None


def test_cat_enemy_apply_damage() -> None:
	cat = CatEnemy(50, 8, (0, 0))
	initial_hp = cat.getHp()
	cat.applyDamage(10)
	assert cat.getHp() == initial_hp - 10


def test_zombie_cat_enemy_apply_damage() -> None:
	zombie = ZombieCatEnemy(75, 12, (0, 0))
	initial_hp = zombie.getHp()
	zombie.applyDamage(15)
	assert zombie.getHp() == initial_hp - 15


def test_poison_cat_enemy_apply_damage() -> None:
	fire_cat = FireCatEnemy(60, 10, (0, 0))
	initial_hp = fire_cat.getHp()
	fire_cat.applyDamage(12)
	assert fire_cat.getHp() == initial_hp - 12


def test_cat_enemy_set_state() -> None:
	cat = CatEnemy(50, 8, (0, 0))
	state = BurntState()
	result = cat.setState(state)
	assert result is True
	assert cat._state is state


def test_zombie_cat_enemy_set_state() -> None:
	zombie = ZombieCatEnemy(75, 12, (0, 0))
	state = BurntState()
	result = zombie.setState(state)
	assert result is True
	assert zombie._state is state


def test_poison_cat_enemy_set_state() -> None:
	fire_cat = FireCatEnemy(60, 10, (0, 0))
	state = PoisonedState()
	result = fire_cat.setState(state)
	assert result is True
	assert fire_cat._state is state


def test_fire_cat_enemy_immunity_to_burnt() -> None:
	fire_cat = FireCatEnemy(60, 10, (0, 0))
	state = BurntState()
	result = fire_cat.setState(state)
	assert result is False
	assert not isinstance(fire_cat._state, BurntState)
