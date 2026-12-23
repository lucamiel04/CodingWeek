"""
Exemples d'intégration de la visualisation dans votre code existant.
"""
import heapq
import time
import os
from typing import Tuple, List, Optional
from src.model.dungeon import Dungeon
from src.model.game_enemy.cat_enemy import CatEnemy as Cat
from src.model.ia_strategy.fear_strategy import FearStrategy
from src.model.structures import Treasure, Wall, Trap, BasicWall, FireTrap, PoisonTrap

# ============= VISUALISATION =============
def display_dungeon(dungeon: Dungeon, enemy: Cat, path: Optional[List[Tuple[int, int]]] = None, 
                   step: int = 0, clear: bool = True):
    """Affiche le donjon dans la console."""
    if clear:
        os.system('cls' if os.name == 'nt' else 'clear')
    
    print(f"\n{'='*50}")
    print(f"ÉTAPE {step} - Position de l'ennemi: {enemy._pos}")
    print('='*50)
    
    # Créer la grille
    grid = [['·' for _ in range(dungeon.width)] for _ in range(dungeon.length)]
    
    # Ajouter le chemin
    if path:
        for x, y in path:
            if 0 <= x < dungeon.width and 0 <= y < dungeon.length:
                grid[y][x] = '•'
    
    # Ajouter les structures
    for structure in dungeon.structures:
        pos = structure.get_pos()
        if pos is None:
            continue
        x, y = pos
        if isinstance(structure, Treasure):
            grid[y][x] = '💎'
        elif isinstance(structure, Wall):
            grid[y][x] = '█'
        elif isinstance(structure, Trap):
            grid[y][x] = '🔥'
    
    # Ajouter l'ennemi (par-dessus tout)
    ex, ey = enemy._pos
    grid[ey][ex] = '🐱'
    
    # Afficher
    print("┌" + "─" * (dungeon.width * 2) + "┐")
    for row in grid:
        print("│" + " ".join(row) + "│")
    print("└" + "─" * (dungeon.width * 2) + "┘")
    
    print("\nLégende: 🐱=Ennemi  💎=Trésor  █=Mur  🔥=Piège  •=Chemin  ·=Vide")


# ============= CRÉATION DU DONJON DE TEST =============
def create_test_dungeon():
    """Crée un donjon de test."""
    
   # Votre code de setup existant
    dungeon = Dungeon(15,10)
    treasure = Treasure()
    treasure.set_pos((13, 5))
    dungeon.addStructure(treasure)
    
    # Ajouter quelques structures
    for y in range(0, 9):
        wall = BasicWall()
        wall.set_pos((5, y))
        if (y == 4):
            wall.apply_damage(60)
        dungeon.addStructure(wall)
    
    # Pièges
    fireTrap = FireTrap()
    fireTrap.set_pos((9, 5))
    dungeon.addStructure(fireTrap)
    
    fireTrap = FireTrap()
    fireTrap.set_pos((7, 4))
    dungeon.addStructure(fireTrap)
    
    fireTrap = FireTrap()
    fireTrap.set_pos((10, 7))
    dungeon.addStructure(fireTrap)
    
    fireTrap = FireTrap()
    fireTrap.set_pos((11, 3))
    dungeon.addStructure(fireTrap)
    
    return dungeon


# ============= FONCTION PRINCIPALE =============
def run_visualization(auto_mode: bool = True, delay: float = 0.5):
    """Lance la visualisation."""
    print("\n" + "="*50)
    print("VISUALISATION A* - TOWER DEFENSE")
    print("="*50)
    
    # Créer le donjon et l'ennemi
    dungeon = create_test_dungeon()
    enemy = Cat()
    enemy._pos = (1, 1)
    strategy = FearStrategy()
    
    # Trouver le trésor
    treasure_pos = strategy._get_treasure_pos(dungeon)
    
    step = 0
    max_steps = 50
    
    # Affichage initial
    path = strategy._astar(enemy._pos, enemy.getAp(), treasure_pos, dungeon)
    display_dungeon(dungeon, enemy, path[1:] if path else None, step)
    
    if not auto_mode:
        input("\nAppuyez sur Entrée pour commencer...")
    else:
        time.sleep(1)
    
    # Boucle de déplacement
    while enemy._pos != treasure_pos and step < max_steps:
        step += 1
        
        # Calculer le nouveau chemin
        path = strategy._astar(enemy._pos, enemy.getAp(), treasure_pos, dungeon)
        
        # Déplacer l'ennemi
        old_pos = enemy._pos
        strategy.move(enemy, dungeon)
        
        # Afficher
        display_dungeon(dungeon, enemy, path[1:] if path else None, step, clear=True)
        
        # Vérifier si l'ennemi est bloqué
        if enemy._pos == old_pos:
            print("\n⚠️ L'ennemi ne peut plus se déplacer!")
            break
        
        # Attendre
        if auto_mode:
            time.sleep(delay)
        else:
            user_input = input("\n[Entrée] Suite | [q] Quitter: ")
            if user_input.lower() == 'q':
                break
    
    # Message final
    if enemy._pos == treasure_pos:
        print("\n🎉 L'ennemi a atteint le trésor!")
    elif step >= max_steps:
        print(f"\n⏱️ Limite de {max_steps} déplacements atteinte!")


# ============= MENU =============
def main():
    """Menu principal."""
    while True:
        print("\n" + "="*50)
        print("MENU - Visualisation A*")
        print("="*50)
        print("1. Mode automatique (0.5s par étape)")
        print("2. Mode automatique rapide (0.2s par étape)")
        print("3. Mode automatique lent (1s par étape)")
        print("4. Mode manuel (appuyer sur Entrée)")
        print("0. Quitter")
        
        choice = input("\nVotre choix: ").strip()
        
        if choice == "1":
            run_visualization(auto_mode=True, delay=0.5)
        elif choice == "2":
            run_visualization(auto_mode=True, delay=0.2)
        elif choice == "3":
            run_visualization(auto_mode=True, delay=1.0)
        elif choice == "4":
            run_visualization(auto_mode=False)
        elif choice == "0":
            print("\nAu revoir!")
            break
        else:
            print("\n❌ Choix invalide!")
        
        input("\nAppuyez sur Entrée pour revenir au menu...")


if __name__ == "__main__":
    main()