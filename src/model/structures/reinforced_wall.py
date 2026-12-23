from .wall import Wall


class ReinforcedWall(Wall):

	def __init__(self, pos: tuple[int, int]) -> None:
		super().__init__(hp=100, cost=50, pos=pos)