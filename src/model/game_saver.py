# src/model/game_saver.py
from src.model.database import SessionLocal
from src.model.models import GameHistory, Structures, EnemySpawners
from src.model.game_manager import GameManager

# structures
from src.model.structures.arrow_moving_trap import ArrowMovingTrap
from src.model.structures.reinforced_wall import ReinforcedWall
from src.model.structures.basic_wall import BasicWall
from src.model.structures.arrow_generator import ArrowGenerator
from src.model.structures.treasure import Treasure
from src.model.structures.poison_trap import PoisonTrap
from src.model.structures.fire_trap import FireTrap

STRUCTURE_FACTORY = {
    "ArrowMovingTrap": ArrowMovingTrap,
    "ReinforcedWall": ReinforcedWall,
    "BasicWall": BasicWall,
    "ArrowGenerator": ArrowGenerator,
    "Treasure": Treasure,
    "PoisonTrap": PoisonTrap,
    "FireTrap": FireTrap,
}

class GameSaver:

    def save(self, game: GameManager, username: str, game_id: int) -> bool:
        session = SessionLocal()

        # delete old save
        session.query(Structures).filter_by(game_id=game_id).delete()
        session.query(GameHistory).filter_by(game_id=game_id).delete()
        session.query(EnemySpawners).filter_by(game_id=game_id).delete()

        history = GameHistory(
            game_id=game_id,
            username=username,
            nb_wave=game.getWaveNumber(),
            gold=game.getGold(),
            score=game.getScore()
        )
        session.add(history)

        for idx, struct in enumerate(game.getGrid()):
            session.add(Structures(
                structure_id=idx,
                game_id=game_id,
                structure_type=type(struct).__name__,
                position_x=struct.pos[0] if struct.pos else None,
                position_y=struct.pos[1] if struct.pos else None,
                hp_left=struct.get_hp() if hasattr(struct, "get_hp") else None,
                direction=getattr(struct, "direction", None)
            ))

        for  idx, (x,y) in enumerate(game.getEnemySpawners()):
            session.add(EnemySpawners(
                game_id=game_id,
                spawner_id=idx,
                position_x=x,
                position_y=y
            ))

        session.commit()
        session.close()
        return True

    def load(self,username: str, game_id: int) -> GameManager | None:
        session = SessionLocal()        

        histories = session.query(GameHistory).filter_by(username=username).all()
        history = None
        for history_elem in histories:
            if history_elem.game_id == int(game_id):
                history = history_elem

        if history is None:
            return None

        game = GameManager()
        game.setWaveNumber(history.nb_wave)
        game.setGold(history.gold)
        game.setScore(history.score)

        structures = session.query(Structures).filter_by(game_id=game_id).all()

        for s in structures:
            cls = STRUCTURE_FACTORY.get(s.structure_type)
            if not cls:
                continue

            pos = (s.position_x, s.position_y) if s.position_x is not None else None
            instance = cls(pos=pos) if pos else cls()

            if s.hp_left is not None and hasattr(instance, "get_max_hp"):
                dmg = instance.get_max_hp() - s.hp_left
                if dmg > 0:
                    instance.apply_damage(dmg)

            game.setGold(history.gold + instance.get_cost() if hasattr(instance, "get_cost") else history.gold)
            game.addStructure(instance)
        
        spawn_points = session.query(EnemySpawners).filter_by(game_id=game_id).all()

        game.setEnemySpawners([(sp.position_x, sp.position_y) for sp in spawn_points])

        session.close()
        return game
