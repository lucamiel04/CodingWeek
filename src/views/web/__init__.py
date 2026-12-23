# Application Flask Web
# Package source du projet Dungeon Manager
from .extensions import *
import os
from .routes import main

def create_app():
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    DB_DIR = os.path.join(BASE_DIR, "data")
    os.makedirs(DB_DIR, exist_ok=True)
    DB_PATH = os.path.join(DB_DIR, "game.db")
    DB_URL = f"sqlite:///{DB_PATH}"
    app = Flask(__name__)
    app.config['DEBUG'] = True
    app.config['SECRET_KEY'] = '?L3s*Fl3vr5_du*Ma1!'
    app.config['SQLALCHEMY_DATABASE_URI'] = DB_URL

    app.register_blueprint(main)
    db.init_app(app)

    return(app)