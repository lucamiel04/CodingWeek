# src/model/init_db.py
from src.model.database import Base, engine
from src.model import models  # IMPORTANT : force l'import des modèles

def init_db():
    Base.metadata.create_all(bind=engine)
    print("Base de données initialisée")

if __name__ == "__main__":
    init_db()
