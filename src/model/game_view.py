from src.model.game_manager import GameManager

class GameView:
    def __init__(self) :
        pass

    def display(self, model: GameManager) -> None:
        raise NotImplementedError

    def onClicked(self, pos: tuple[int,int]) :
        pass

    def onStartWaveClicked(self) :
        pass

    def onSaveClicked(self) :
        pass

    def update(self, model: GameManager, event: int = 0) -> None:
        self.display(model)
