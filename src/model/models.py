# src/model/models.py
from sqlalchemy import Column, Integer, String, ForeignKey, PrimaryKeyConstraint
from src.model.database import Base
import bcrypt

# ===================== USER =====================

class UserData(Base):
    __tablename__ = "userdata"

    username = Column(String(80), primary_key=True)
    password = Column(String(100), nullable=False)

    def __init__(self, username, password):
        self.username = username
        self.password = bcrypt.hashpw(
            password.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

    def check_password(self, password):
        return bcrypt.checkpw(
            password.encode("utf-8"),
            self.password.encode("utf-8")
        )

# ===================== GAME =====================

class GameHistory(Base):
    __tablename__ = "gamehistory"

    game_id = Column(Integer, primary_key=True)
    username = Column(String(80), ForeignKey("userdata.username"))
    nb_wave = Column(Integer, nullable=False)
    gold = Column(Integer, nullable=False)
    score = Column(Integer, nullable=False)

# ===================== STRUCTURES =====================

class Structures(Base):
    __tablename__ = "structures"

    game_id = Column(Integer, ForeignKey("gamehistory.game_id"))
    structure_id = Column(Integer)

    structure_type = Column(String(80), nullable=False)
    position_x = Column(Integer)
    position_y = Column(Integer)
    hp_left = Column(Integer)
    direction = Column(String(10))

    __table_args__ = (
        PrimaryKeyConstraint("game_id", "structure_id"),
    )

# =================== Enemy Spawners ===================
class EnemySpawners(Base):
    __tablename__ = "enemyspawners"

    game_id = Column(Integer, ForeignKey("gamehistory.game_id"))
    spawner_id = Column(Integer)


    position_x = Column(Integer)
    position_y = Column(Integer)

    __table_args__ = (
        PrimaryKeyConstraint("game_id", "spawner_id"),
    )