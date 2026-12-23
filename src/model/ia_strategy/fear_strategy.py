from __future__ import annotations
import heapq
from typing import Any, List, Optional, Tuple
from .ia_strategy import IaStrategy
from src.model.structures import Treasure, Wall, Trap
from src.model.dungeon import Dungeon   
from src.model.state import StateEnemy, BurntState, PoisonedState, NeutralState
from math import sqrt


class FearStrategy(IaStrategy):
    class Node:
        #Représente une case de la grille pour l'algorithme A*
        def __init__(self, pos: Tuple[int, int], parent: Optional[FearStrategy.Node] = None, g: float = 0, h: float = 0):
            self.pos = pos
            self.parent = parent
            self.g = g  # Coût du chemin parcouru
            self.h = h  # Estimation jusqu'à la cible
            self.f = g + h  # Score total

        def __lt__(self, other: FearStrategy.Node) -> bool:
            return self.f < other.f

    def next_pos(self, enemy: Any, d: Dungeon) -> tuple:
        # Récupération de la position de l'ennemi
        start_pos = enemy.getPos()
        # Récupération de la position du trésor
        treasure_pos = self._get_treasure_pos(d)
        # Calcul du chemin avec A*
        path = self._astar(start_pos, enemy.getAp(), enemy.getImmunity(), treasure_pos, d)

        if path and len(path) > 1:
            # Le premier élément est le point de départ, on prend le suivant
            next_pos = path[1]
            return next_pos
    
    def _astar(self, start: Tuple[int, int], attack_point: int, immunity: StateEnemy, goal: Tuple[int, int], grid: Any) -> List[Tuple[int, int]]:
        open_list = []
        closed_set = set()

        # Initialisation
        start_node = self.Node(start, None, 0, self._heuristic(start, goal))
        heapq.heappush(open_list, start_node)

        while open_list:
            current_node = heapq.heappop(open_list)

            if current_node.pos == goal:
                return self._reconstruct_path(current_node)

            closed_set.add(current_node.pos)

            # Analyse des voisins (Haut, Bas, Gauche, Droite)
            for dx, dy in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                neighbor_pos = (current_node.pos[0] + dx, current_node.pos[1] + dy)

                # Calcul du coût : 1 par défaut, + pénalité si c'est un piège
                move_cost = 1
                
                if not self._is_valid(neighbor_pos, grid) or neighbor_pos in closed_set:
                    continue
                
                # On peut casser les murs mais demande un effort supplémentaire
                if self._is_wall(neighbor_pos[0], neighbor_pos[1], grid):
                    wall = grid.getStruct(neighbor_pos)
                    move_cost = int( (wall[0].get_hp()) / attack_point )  # Coût petit pour casser un mur

                if self._is_trap(neighbor_pos[0], neighbor_pos[1], grid):
                    trap = grid.getStruct(neighbor_pos)
                    if hasattr(trap[0], 'get_state'):
                        trapState = trap[0].get_state()
                    else :
                        trapState = None
                    move_cost = 20  # Les ennemis essaieront d'éviter les pièges à tout prix (sauf s'ils sont immunisés)
                    if trapState is not None and type(immunity) == type(trapState):
                        move_cost = 1  # Pas de pénalité si immunisé

                g_score = current_node.g + move_cost
                h_score = self._heuristic(neighbor_pos, goal)
                neighbor_node = self.Node(neighbor_pos, current_node, g_score, h_score)

                # Si une meilleure route vers ce voisin existe déjà, on ignore
                if any(open_node.pos == neighbor_pos and open_node.g <= g_score for open_node in open_list):
                    continue

                heapq.heappush(open_list, neighbor_node)

        return []  # Aucun chemin trouvé

    def _heuristic(self, a: Tuple[int, int], b: Tuple[int, int]) -> float:
        # Distance à vol d'oiseau
        return sqrt((a[0] - b[0])**2 +(a[1] - b[1])**2)

    def _is_valid(self, pos: Tuple[int, int], grid: Any) -> bool:
        # Vérifie si la position est dans les limites de la grille
        x, y = pos
        return (0 <= x < grid._width and 
                0 <= y < grid._length)
    def _reconstruct_path(self, node: Node) -> List[Tuple[int, int]]:
        # Reconstruit le chemin à partir du nœud final
        path = []
        while node:
            path.append(node.pos)
            node = node.parent
        return path[::-1]

    def _is_wall(self, x: int, y: int, grid : Dungeon) -> bool:
        #Vérifie si la position contient un mur
        structure = grid.getStruct((x, y))
        return len(structure) > 0 and isinstance(structure.pop(), Wall)
        
    def _is_trap(self, x: int, y: int, grid : Dungeon) -> bool:
        #Vérifie si la position contient un piège
        structure = grid.getStruct((x, y))
        return len(structure) > 0 and isinstance(structure.pop(), Trap)
    
    def _get_treasure_pos(self, d: Dungeon) -> Tuple[int, int]:
        #Retourne la position du trésor dans la grille.
        for x in range(d._width):
            for y in range(d._length):
                strpos = (x, y)
                s = d.getStruct(strpos)
                if len(s) > 0 :
                    for struct in s:
                        if isinstance(struct, Treasure):
                            return (x, y)
    
    def get_difficulty_coefficient(self) -> float:
        return 1.5