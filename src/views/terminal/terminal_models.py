from sqlalchemy import Column, Integer, String, ForeignKey, create_engine, PrimaryKeyConstraint
from sqlalchemy.orm import declarative_base, sessionmaker
import bcrypt

# Déclaration de la base
Base = declarative_base()

# Création du moteur SQLite
engine = create_engine("sqlite:///data/game.db", echo=False)  # echo=True pour debug
Session = sessionmaker(bind=engine)

# ===================== MODELS =====================

class UserData(Base):
    __tablename__ = "userdata"

    username = Column(String(80), primary_key=True, unique=True, nullable=False)
    password = Column(String(100), nullable=False)

    def __init__(self, username, password):
        self.username = username
        self.password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')

    def check_password(self, password):
        return bcrypt.checkpw(password.encode('utf-8'), self.password.encode('utf-8'))


class GameHistory(Base):
    __tablename__ = "gamehistory"

    game_id = Column(Integer, primary_key=True)
    username = Column(String(80), ForeignKey('userdata.username'), nullable=False)
    nb_wave = Column(Integer, nullable=False)
    gold = Column(Integer, nullable=False)
    score = Column(Integer, nullable=False)

    def __init__(self, game_id, username, nb_wave, gold, score):
        self.game_id = game_id
        self.username = username
        self.nb_wave = nb_wave
        self.gold = gold
        self.score = score


class Structures(Base):
    __tablename__ = "structures"

    structure_id = Column(Integer, primary_key=True)
    game_id = Column(Integer, ForeignKey('gamehistory.game_id'), nullable=False)
    structure_type = Column(String(80), nullable=False)
    position_x = Column(Integer, nullable=True)
    position_y = Column(Integer, nullable=True)
    hp_left = Column(Integer, nullable=True)
    direction = Column(String(10), nullable=True)

    def __init__(self, game_id, structure_id, structure_type, position_x, position_y, hp_left, direction):
        self.structure_id = structure_id
        self.game_id = game_id
        self.structure_type = structure_type
        self.position_x = position_x
        self.position_y = position_y
        self.hp_left = hp_left
        self.direction = direction

# =================== Enemy Spawners ===================
class EnemySpawners(Base):
    __tablename__ = "enemyspawners"

    game_id = Column(Integer, ForeignKey("gamehistory.game_id"), nullable=False)
    spawner_id = Column(Integer, primary_key=True)
    position_x = Column(Integer, nullable=True)
    position_y = Column(Integer, nullable=True)

    def __init__(self, game_id, spawner_id,position_x, position_y):
        self.game_id = game_id
        self.spawner_id = spawner_id
        self.position_x = position_x
        self.position_y = position_y


# ===================== UTILITAIRES =====================

def get_session():
    """Retourne une session SQLAlchemy"""
    return Session()
