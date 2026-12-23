from .ia_strategy.ia_strategy import IaStrategy


class ScoreCalculator:
	def compute_score(self, nb_wave: int, strategy: IaStrategy) -> int:
		coefficient = strategy.get_difficulty_coefficient()
		return int(nb_wave * coefficient)
