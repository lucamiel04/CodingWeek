import time
from src.model.game_manager import GameManager
from src.model.game_view import GameView
from src.model.structures.wall import Wall
from src.model.structures.arrow_moving_trap import ArrowMovingTrap
from src.model.structures.reinforced_wall import ReinforcedWall
from src.model.structures.basic_wall import BasicWall
from src.model.structures.arrow_generator import ArrowGenerator
from src.model.structures.treasure import Treasure
from src.model.structures.poison_trap import PoisonTrap
from src.model.structures.fire_trap import FireTrap
from src.model.game_saver import GameSaver
from src.model.ia_strategy.ia_strategy import IaStrategy

class GameController:
    def __init__(self, id: int, username: str) -> None:
        self._model = GameManager()
        self._view : GameView = None
        self.id = id
        self.username = username
        self._isSimulationRunning = False
        self._dim = self._model.getGridDimensions()
        return
    
    def placeStructure(self, structure_type: str, position: tuple[int, int],direction: str = "up") -> bool:
        if position in self._model.getEnemySpawners() or self._model.getStruct(position):
            return False
        structure = None
        if structure_type == "ReinforcedWall":
            structure = ReinforcedWall(pos=position)
        elif structure_type == "BasicWall":
            structure = BasicWall(pos=position)
        elif structure_type == "ArrowGenerator":
            structure = ArrowGenerator(pos=position, direction=direction)
        elif structure_type == "Treasure":
            structures = self._model.getGrid()
            if self._model.isTreasurePlaced():
                treasure = next((s for s in structures if isinstance(s, Treasure)), None)
                self.removeStructure(treasure.get_pos())
            structure = Treasure(pos=position)
        elif structure_type == "PoisonTrap":
            structure = PoisonTrap(pos=position)
        elif structure_type == "FireTrap":
            structure = FireTrap(pos=position)
        if structure and structure.get_cost() <= self.getGold():
            return self._model.addStructure(structure)
        return False
    
    def isTreasurePlaced(self) -> bool:
        return self._model.isTreasurePlaced()
    
    def setView(self, view: GameView) -> None:
        self._view = view
        self._model.addObserver(self._view)
        return

    def getScore(self) -> int:
        return self._model.getScore()
    
    def getCost(self, structure_type: str) -> int:
        temp_structure = None
        if structure_type == "ReinforcedWall":
            temp_structure = ReinforcedWall(pos=(0,0))
        elif structure_type == "BasicWall":
            temp_structure = BasicWall(pos=(0,0))
        elif structure_type == "ArrowGenerator":
            temp_structure = ArrowGenerator(pos=(0,0))
        elif structure_type == "ArrowMovingTrap":
            temp_structure = ArrowMovingTrap(pos=(0,0))
        elif structure_type == "Treasure":
            temp_structure = Treasure(pos=(0,0))
        elif structure_type == "PoisonTrap":
            temp_structure = PoisonTrap(pos=(0,0))
        elif structure_type == "FireTrap":
            temp_structure = FireTrap(pos=(0,0))
        if temp_structure:
            return self._model.getCost(temp_structure)
        return -1
    
    def removeStructure(self, position: tuple[int, int]) -> bool:
        return self._model.deleteStructure(position)
    
    def repairWall(self, position: tuple[int, int]) -> bool:
        getStructs = self._model.getStruct(position)
        if not getStructs:
            return False
        if not any(isinstance(s, Wall) for s in getStructs):
            return False
        wall = next(s for s in getStructs if isinstance(s, Wall))
        repair_cost = self._model.getRepairCost(wall)
        if repair_cost > self._model.getGold():
            return False
        return self._model.repairWall(position)
    
    def setSimulationState(self, state: bool) -> None:
        self._isSimulationRunning = state
        if state :
            self.update()
        return
    
    def startWave(self) -> None:
        self._model.newWave(self._model.getStrategy())
        self.setSimulationState(True)
        return

    def isTreasurePlaced(self) -> bool:
        return self._model.isTreasurePlaced()
    
    def update(self) -> None:
        self._model.updateSimulation()
        self._model.notifyObservers()
        time.sleep(0.5)
        if self._isSimulationRunning :
            self.update()
        return
    
    def setStrategy(self, strat: IaStrategy) -> None:
        self._model.setStrategy(strat)
        return

    def getGrid(self) -> list:
        return self._model.getGrid()
    
    def getGold(self) -> int:
        return self._model.getGold()
    
    def saveGame(self) -> bool:
        gameSaver = GameSaver()
        return gameSaver.save(self._model, self.username, self.id)
    
    def loadGame(self, id: int) -> bool:
        gameSaver = GameSaver()
        loaded_model = gameSaver.load(self.username,id)
        if loaded_model is None:
            return False
        self._model = loaded_model
        return True
    
    def getRepairCost(self, position: tuple[int, int]) -> int:
        getStructs = self._model.getStruct(position)
        if not getStructs:
            return -1
        if not any(isinstance(s, Wall) for s in getStructs):
            return -1
        wall = next(s for s in getStructs if isinstance(s, Wall))
        repair_cost = self._model.getRepairCost(wall)
        return repair_cost
    
    def getWaveNumber(self) -> int:
        return self._model.getWaveNumber()
    
    def setStructureDirection(self, position: tuple[int, int], direction: str) -> bool:
        getStructs = self._model.getStruct(position)
        if not getStructs:
            return False
        if not any(isinstance(s, ArrowGenerator) for s in getStructs):
            return False
        arrow_generator = next(s for s in getStructs if isinstance(s, ArrowGenerator))
        arrow_generator.setDirection(direction)
        return True

