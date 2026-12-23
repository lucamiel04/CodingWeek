import os
import getpass

from src.controllers.game_controller import GameController
from src.model.structures.basic_wall import BasicWall
from src.model.structures.reinforced_wall import ReinforcedWall
from src.model.structures.arrow_generator import ArrowGenerator
from src.model.structures.arrow_moving_trap import ArrowMovingTrap
from src.model.structures.treasure import Treasure
from src.model.structures.poison_trap import PoisonTrap
from src.model.structures.fire_trap import FireTrap
from src.model.ia_strategy.fear_strategy import FearStrategy
from src.model.ia_strategy.neutral_strategy import NeutralStrategy
from .terminal_models import get_session, UserData, GameHistory, EnemySpawners

global gameController,game_view
gameController = None
game_view = None
session = get_session()

def displayDungeon() -> None:
    structures = gameController.getGrid()
    if gameController._model.getWave() is None :
        enemies = []
    else :
        enemies = gameController._model.getEnemies()
    enemy_spawners = gameController._model.getEnemySpawners()
    print("  ",end=" ")
    for i in range(gameController._dim[0]) :
        print(str(i) + (" " if i<10 else ""),end=(" " if i<100 else ""))
    print()
    for y in range(gameController._dim[1]):
        print(str(y) + (" " if y<10 else ""), end=(" " if i<100 else ""))
        for x in range(gameController._dim[0]):
            cell_structures = [s for s in structures if s.pos == (x, y)]
            structure = cell_structures[0] if cell_structures else None
            if not enemies :
                enemy_in_cell = False
            else :
                enemy_in_cell = any(e.getPos() == (x, y) for e in enemies)
            symbol = ". "
            if enemy_in_cell:
                symbol = "😺"
                print(symbol, end=" ")
                continue
            if (x,y) in enemy_spawners:
                symbol = "🛖 "
                print(symbol, end=" ")
                continue
            if structure:
                if isinstance(structure,BasicWall):
                    symbol = "🧱"
                elif isinstance(structure,ReinforcedWall):
                    symbol = "🛡️"
                elif isinstance(structure,ArrowGenerator):
                    symbol = "🏹"
                elif isinstance(structure,ArrowMovingTrap):
                    symbol = "💥"
                elif isinstance(structure,Treasure):
                    symbol = "💰"
                elif isinstance(structure,PoisonTrap):
                    symbol = "☠️"
                elif isinstance(structure,FireTrap):
                    symbol = "🔥"
            print(symbol, end=" ")
        print()

from src.model.game_view import GameView

class TerminalView(GameView):
    def display(self, model):
        os.system("cls" if os.name == "nt" else "clear")
        displayDungeon()
    def update(self, model, event: int = 0) :
        global gameController,game_view
        super().update(model, event)
        if event == 1 or event == 2 :
            os.system("cls" if os.name == "nt" else "clear")
            gameController.setSimulationState(False)
            if event == 1 :
                gameController = GameController(gameController.id,gameController.username)
                gameController.setView(game_view)
                print("Game Over! The treasure has been stolen!")
            else :
                score = gameController._model.getScore()
                print("Victory! You have defended the treasure!")
                print("Your score is:", score)
                print("You earned ", score * 100, " Gold!")
            input("Press Enter to continue...")

def __main__() -> None:
    global gameController,game_view
    logged = False
    game_id = 0
    game_view = TerminalView()
    while True:
        if logged :
            # Clear terminal
            os.system("cls" if os.name == "nt" else "clear")
            print("Dungeon State:")
            print("------------------------------------------------")
            print("Wave : ",gameController.getWaveNumber())
            print("Gold : ",gameController.getGold(),"$")
            print("------------------------------------------------")
            displayDungeon()
            print("------------------------------------------------")
            print(f"Legend : 🧱 BasicWall({gameController.getCost("BasicWall")}$) | 🛡️ ReinforcedWall({gameController.getCost("ReinforcedWall")}$) | 🏹 ArrowGenerator({gameController.getCost("ArrowGenerator")}$) \n\t 💰 Treasure | ☠️ PoisonTrap({gameController.getCost("PoisonTrap")}$) | 🔥 FireTrap({gameController.getCost("FireTrap")}$)")
            print("------------------------------------------------")
            print("Commands: Place (P), Delete (D), Repair (R), Save (S), Load (L), Quit (Q)")
            print("------------------------------------------------")
            print("Start Game : FearStrategy (1) NeutralStrategy (2)")
            print("------------------------------------------------")
            command = input("Enter command: ")
            if command == "P" :
                command = input("Enter structure type and position x y (e.g., BasicWall 5 10): ")
                parts = command.split()
                if len(parts) == 3:
                    structure_type = parts[0]
                    direction = "up"
                    if structure_type == "ArrowGenerator":
                        direction = input("Enter direction for ArrowGenerator (up, down, left, right): ")
                        if direction not in ["up", "down", "left", "right"]:
                            print("Invalid direction.")
                            input("Press Enter to continue...")
                            continue
                    try:
                        x = int(parts[1])
                        y = int(parts[2])
                        success = gameController.placeStructure(structure_type, (x, y),direction)
                        if success:
                            print(f"Placed {structure_type} at ({x}, {y})")
                        else:
                            if gameController.getGold() < gameController.getCost(structure_type):
                                print(f"Not enough gold to place {structure_type}.")
                                input("Press Enter to continue...")
                            print(f"Failed to place {structure_type} at ({x}, {y})")
                    except ValueError:
                        print("Invalid position coordinates.")
                        input("Press Enter to continue...")
                else:
                    print("Invalid command format.")
                    input("Press Enter to continue...")
            elif command == "D" :
                command = input("Enter position x y to remove structure (e.g., 5 10): ")
                parts = command.split()
                if len(parts) == 2:
                    try:
                        x = int(parts[0])
                        y = int(parts[1])
                        success = gameController.removeStructure((x, y))
                        if success:
                            print(f"Removed structure at ({x}, {y})")
                        else:
                            print(f"Failed to remove structure at ({x}, {y})")
                    except ValueError:
                        print("Invalid position coordinates.")
                        input("Press Enter to continue...")
                else:
                    print("Invalid command format.")
                    input("Press Enter to continue...")
            elif command == "R" :
                command = input("Enter position x y to repair wall (e.g., 5 10): ")
                parts = command.split()
                if len(parts) == 2:
                    try:
                        x = int(parts[0])
                        y = int(parts[1])
                        success = gameController.repairWall((x, y))
                        if success:
                            print(f"Repaired wall at ({x}, {y})")
                        else:
                            print(f"Failed to repair wall at ({x}, {y})")
                    except ValueError:
                        print("Invalid position coordinates.")
                        input("Press Enter to continue...")
                else:
                    print("Invalid command format.")
                    input("Press Enter to continue...")
            elif command == "S" :
                gameController.saveGame()
                print("Game Saved !")
                input("Press Enter to continue...")
            elif command == "L" :
                saved_games = session.query(GameHistory).filter_by(username=gameController.username).all()
                if not saved_games :
                    print("No saved games found.")
                    input("Press Enter to continue...")
                    continue
                print("Saved Games:")
                for sg in saved_games :
                    print(f"ID: {sg.game_id} | Wave: {sg.nb_wave} | Score: {sg.score} | Gold: {sg.gold}")
                load_id = input("Enter the ID of the game to load: ")
                if not load_id.isdigit() :
                    print("Invalid game ID.")
                    input("Press Enter to continue...")
                    continue
                gameController = GameController(load_id,gameController.username)
                gameController.loadGame(load_id)
                gameController.setView(game_view)
            elif command == "Q" :
                break
            elif command == "1" :
                if gameController.isTreasurePlaced() == False :
                    print("You must place the treasure before starting a wave.")
                    input("Press Enter to continue...")
                    continue
                gameController.setStrategy(FearStrategy())
                gameController.startWave()
            elif command == "2" :
                if gameController.isTreasurePlaced() == False :
                    print("You must place the treasure before starting a wave.")
                    input("Press Enter to continue...")
                    continue
                gameController.setStrategy(NeutralStrategy())
                gameController.startWave()
        else :
            os.system("cls" if os.name == "nt" else "clear")
            print("Welcome to the Dungeon Game!")
            log = input("Enter [L] login [R] register [Q] quit : ")
            if log == "L" :
                username = input("Username: ")
                password = getpass.getpass("Password: ")
                existing_user = session.query(UserData).filter_by(username=username).first()
                if existing_user and existing_user.check_password(password):
                    logged = True
                    game_id = session.query(GameHistory).filter_by(username=username).count()
                    username = existing_user.username
                    gameController = GameController(game_id,username)
                    gameController.setView(game_view)
                    print("GameController crée")
                else :
                    print("Invalid username or password. Please try again.")   
                    input("Press Enter to continue...")             
            elif log == "R" :
                username = input("Username: ")
                password = getpass.getpass("Password: ")
                confirm_password = getpass.getpass("Confirm Password: ")
                if password != confirm_password :
                    print("Passwords do not match. Please try again.")
                    input("Press Enter to continue...")
                else :
                    existing_user = session.query(UserData).filter_by(username=username).first()   
                    if not(existing_user):
                        new_user = UserData(username=username, password=password)
                        session.add(new_user)
                        session.commit()
            elif log == "Q" :
                break
    return

if __name__ == "__main__":
    __main__()
