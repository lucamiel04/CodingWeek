import pytest

from src.model.score import ScoreCalculator
from src.model.ia_strategy.ia_strategy import IaStrategy
from src.model.game_enemy.game_enemy import GameEnemy
from src.model.dungeon import Dungeon


class MockEasyStrategy(IaStrategy):
	def next_pos(self, e: GameEnemy, d: Dungeon) -> tuple:
		return None
	def move(self, e: GameEnemy, d: Dungeon) -> None:
		return
	
	def get_difficulty_coefficient(self) -> float:
		return 1.0


class MockMediumStrategy(IaStrategy):
	def next_pos(self, e: GameEnemy, d: Dungeon) -> tuple:
		return None
	def move(self, e: GameEnemy, d: Dungeon) -> None:
		return
	
	def get_difficulty_coefficient(self) -> float:
		return 1.5


class MockHardStrategy(IaStrategy):
	def next_pos(self, e: GameEnemy, d: Dungeon) -> tuple:
		return None
	def move(self, e: GameEnemy, d: Dungeon) -> None:
		return
	
	def get_difficulty_coefficient(self) -> float:
		return 2.0


def test_score_easy_strategy() -> None:
	calculator = ScoreCalculator()
	strategy = MockEasyStrategy()
	score = calculator.compute_score(nb_wave=5, strategy=strategy)
	assert score == 5


def test_score_medium_strategy() -> None:
	calculator = ScoreCalculator()
	strategy = MockMediumStrategy()
	score = calculator.compute_score(nb_wave=10, strategy=strategy)
	assert score == 15


def test_score_hard_strategy() -> None:
	calculator = ScoreCalculator()
	strategy = MockHardStrategy()
	score = calculator.compute_score(nb_wave=7, strategy=strategy)
	assert score == 14


def test_score_wave_zero() -> None:
	calculator = ScoreCalculator()
	strategy = MockMediumStrategy()
	score = calculator.compute_score(nb_wave=0, strategy=strategy)
	assert score == 0

