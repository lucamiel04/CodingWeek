
from math import ceil
import random
from src.model.dungeon import Dungeon
from src.model.game_enemy.game_enemy import GameEnemy
from src.model.ia_strategy.ia_strategy import IaStrategy
from src.model.ia_strategy.fear_strategy import FearStrategy
from src.model.score import ScoreCalculator
from src.model.wave.wave import Wave
from src.model.observer import Observer
from src.model.structures.structure import Structure
from src.model.structures.wall import Wall
from src.model.structures.trap import Trap
from src.model.structures.treasure import Treasure

class GameManager:
    def __init__(self) -> None :
        self._dungeon = Dungeon()
        self._nb_wave = 1
        self._strategy: IaStrategy = FearStrategy()
        self._current_wave = None
        self._gold = 500
        self._calculator = ScoreCalculator()
        self._score = 0
        self._observers: list[Observer] = []
        self._num_updates = 0
        self._enemy_spawners: list[tuple[int,int]] = []
        self.addEnemySpawner()

    def getEnemySpawners(self) -> list[tuple[int,int]] :
        return self._enemy_spawners
    
    def setEnemySpawners(self,enemy_spawners:list[tuple[int,int]]) -> None:
        self._enemy_spawners = enemy_spawners
        return
    
    def addEnemySpawner(self) -> None:
        dim = self.getGridDimensions()
        validPositions: list[tuple[int,int]] = []
        if dim[0]*dim[1]-len(self._dungeon.getStructures())-len(self._enemy_spawners) > 0:
            for i in range(dim[0]):
                for j in range(dim[1]):
                    if (i,j) not in [structure.get_pos() for structure in self._dungeon.getStructures()] and (i,j) not in self._enemy_spawners:
                        validPositions.append((i,j))
        if len(validPositions) > 0 :
            self._enemy_spawners.append(random.choice(validPositions))
        return

    def newWave(self, strat: IaStrategy) -> None:
        self._strategy = strat
        self._current_wave = Wave(self._strategy, self._nb_wave,self._enemy_spawners)
        self._num_updates = 0
        return
    
    def getEnemies(self) -> list[GameEnemy]:
        if self._current_wave :
            return self._current_wave.getEnemies(self._num_updates)
        return []
    
    def getGridDimensions(self) -> tuple[int,int] :
        return self._dungeon.getGridDimensions()

    def updateSimulation(self) -> None:
        self._num_updates += 1
        self._dungeon.updateStructure()
        enemies = self.getEnemies()
        if not enemies :
            self.victory()
            return
        for enemy in enemies :
            enemy.update()
            isThereTreasure = any(isinstance(s, Treasure) for s in self.getStruct(enemy.getPos()))
            if isThereTreasure :
                self.gameOver()
                return
            next_pos = self._strategy.next_pos(enemy,self._dungeon)
            if next_pos is not None :
                structures = self.getStruct(next_pos)
                if not structures :
                    enemy.setPos(next_pos)
                else :
                    isThereTreasure = any(isinstance(s, Treasure) for s in structures)
                    if isThereTreasure :
                        self.gameOver()
                        return
                    isThereWall = any(isinstance(s, Wall) for s in structures)
                    if not isThereWall :
                        enemy.setPos(next_pos)
                    else :
                        for s in structures :
                            if isinstance(s, Wall) :
                                wall: Wall = s
                                wall.apply_damage(enemy.getAp())
                    for s in structures :
                        if hasattr(s, 'update'):
                            s.update()
                        if not isinstance(s, Wall) :
                            trap: Trap = s
                            if trap.is_ready() :
                                enemy.applyDamage(trap.get_damage())
                                enemy.setState(trap.get_state())
                                trap.reset_cooldown()
        return
    
    def getWave(self) -> Wave:
        return self._current_wave
    
    def setWaveNumber(self, wave_number: int) -> None:
        self._nb_wave = wave_number
        return
    
    def clearWave(self) -> None:
        if self._current_wave :
            self._current_wave.clearWave()
        return
    
    def isTreasurePlaced(self) -> bool:
        return self._dungeon.isTreasurePlaced()

    def gameOver(self) -> bool:
        self.clearWave()
        self.notifyObservers(event = 1)

    def victory(self) -> bool:
        self.clearWave()
        self._nb_wave += 1
        if self._nb_wave % 3 == 0:
            self.addEnemySpawner()
        self.setScore(self.getScore()+self._calculator.compute_score(self._nb_wave, self._strategy))
        self._gold += self.getScore() * 100
        self.notifyObservers(event = 2)

    def setStrategy(self, strat: IaStrategy) -> None:
        self._strategy = strat
        return
    
    def getCost(self,s: Structure) -> int:
        return s.get_cost()

    def addStructure(self, s: Structure) -> bool:
        placed = self._dungeon.addStructure(s)
        if placed :
            self._gold -= s.get_cost()
        return placed
    
    def getRepairCost(self, wall: Wall) -> int:
        return wall.get_cost()-ceil(wall.get_hp()/wall.get_max_hp()*wall.get_cost())
    
    def deleteStructure(self, pos: tuple[int,int]) -> bool:
        structures = self._dungeon.getStruct(pos)
        if not structures : 
            return False
        s = structures[0]
        deleted = self._dungeon.deleteStructure(pos)
        if deleted :
            if isinstance(s, Wall):
                self._gold += s.get_cost()-self.getRepairCost(s)
            else:
                self._gold += s.get_cost()
        return deleted
    
    def repairWall(self, pos: tuple[int,int]) -> bool:
        repaired = self._dungeon.repairWall(pos)
        if repaired :
            self._gold -= self.getRepairCost(self._dungeon.getStruct(pos)[0])
        return repaired
    
    def getStruct(self, pos: tuple[int,int]) -> list[Structure]:
        return self._dungeon.getStruct(pos)
    
    def addObserver(self,o: Observer) :
        self._observers.append(o)
        return
    
    def getGrid(self) -> list[Structure]:
        return self._dungeon.getGrid()
    
    def notifyObservers(self, event : int = 0) :
        for observer in self._observers :
            observer.update(self, event)
        return
    
    def getGold(self) -> int:
        return self._gold
    
    def setGold(self, gold: int) -> None:
        self._gold = gold
        return
    
    def getStrategy(self) -> IaStrategy:
        return self._strategy
    
    def getWaveNumber(self) -> int:
        return self._nb_wave
    
    def getScore(self) -> int:
        return self._score
    
    def setScore(self, score: int) -> None:
        self._score = score
        return