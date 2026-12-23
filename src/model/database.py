# src/model/database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///data/game.db"

Base = declarative_base()
engine = create_engine(DATABASE_URL, echo=False)

SessionLocal = sessionmaker(bind=engine)
