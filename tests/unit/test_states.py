from src.model.state import BurntState, NeutralState, PoisonedState, StateEnemy


def test_burnt_state_defaults() -> None:
	state = BurntState()
	assert state._duration == 3
	assert state.getDamage() == 5


def test_burnt_state_update() -> None:
	state = BurntState()
	assert state._duration == 3
	state.update()
	assert state._duration == 2
	state.update()
	assert state._duration == 1


def test_poisoned_state_defaults() -> None:
	state = PoisonedState()
	assert state._duration == 5
	assert state.getDamage() == 3


def test_poisoned_state_update() -> None:
	state = PoisonedState()
	for i in range(3):
		state.update()
		assert state._duration == 5 - i - 1


def test_neutral_state() -> None:
	state = NeutralState()
	assert state._duration == -1
	assert state.getDamage() == 0
	state.update()

