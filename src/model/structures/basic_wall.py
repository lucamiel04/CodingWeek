from .wall import Wall


class BasicWall(Wall):

	def __init__(self, pos: tuple[int, int]) -> None:
		super().__init__(hp=50, cost=20, pos=pos)