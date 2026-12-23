from flask import Blueprint, render_template, redirect, session, request, jsonify
from .extensions import db

from ...model.models import UserData, GameHistory
from src.controllers.game_controller import GameController

from src.model.ia_strategy.fear_strategy import FearStrategy
from src.model.ia_strategy.neutral_strategy import NeutralStrategy

from src.model.structures import Wall, BasicWall, ReinforcedWall


from src.model.game_view import GameView

global loaded
loaded = False

gameController = None
game_view = None

main = Blueprint("main", __name__)

class WebView(GameView):
    def display(self, model):
        return
    def update(self, model, event: int = 0) :
        global gameController,game_view
        super().update(model, event)
        if event == 1 or event == 2 :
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

@main.route("/")
def index():
    if session.get("username"):
        existing_user = db.session.query(UserData).filter_by(username=session["username"]).first()
        if existing_user:
            return redirect("/menu")
    return redirect("/login")


@main.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        existing_user = db.session.query(UserData).filter_by(username=username).first()
        if existing_user:
            return redirect("/register")

        new_user = UserData(username=username, password=password)
        db.session.add(new_user)
        db.session.commit()
        return redirect("/login")

    return render_template("register.html")


@main.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        user = db.session.query(UserData).filter_by(username=username).first()

        if user and user.check_password(password):
            session["username"] = user.username
            return redirect("/menu")

        return redirect("/login")

    return render_template("login.html")


@main.route("/menu", methods=["GET", "POST"])
def menu():
    global game_view, loaded
    loaded = False

    if game_view is None:
        game_view = WebView()
    if not session.get("username"):
        return redirect("/login")

    user = db.session.query(UserData).filter_by(username=session["username"]).first()

    return render_template("menu.html", user=user)

@main.route('/tuto',methods=['GET'])
def tuto():
    if not session.get("username"):
        return redirect("/login")
    return render_template('tuto.html')

@main.route('/replay', methods=['GET'])
def replay():

    if not session.get("username"):
        return redirect("/login")
        
    db_games = db.session.query(GameHistory).filter_by(username=session["username"]).all()
    games = [{"id": games.game_id, "score": games.score, "wave": games.nb_wave} for games in db_games]
    
    return render_template('replay.html', games=games)

@main.post("/load-game")
def load_game():
    global gameController, game_view, loaded

    # Vérifier si l'utilisateur est connecté
    if not session.get("username"):
        return jsonify({"error": "Not logged in"}), 401

    # Récupérer le game_id depuis la requête
    data = request.get_json()
    game_id = data.get("game_id")
    
    # Vérifier que le game_id est fourni
    if game_id is None:
        return jsonify({"error": "Missing game_id"}), 400

    username = session["username"]

    # Vérifier si la sauvegarde existe pour cet utilisateur
    save = db.session.query(GameHistory).filter_by(
        game_id=game_id,
        username=username
    ).first()

    if not save:
        return jsonify({"error": "Save not found"}), 404

    # Charger la partie
    loaded = True
    gameController = GameController(game_id, username)
    gameController.loadGame(game_id)
    gameController.setView(game_view)
    print("GameController loaded for replay in /load-game")
    
    return jsonify({"success": True}), 200


@main.route("/game", methods=["GET", "POST"])
def game():
    if not session.get("username"):
        return redirect("/login")

    
    global gameController, game_view
    
    if loaded == False :
        user = db.session.query(UserData).filter_by(username=session["username"]).first()
        game_id = db.session.query(GameHistory).filter_by(username=user.username).count()
        gameController = GameController(game_id, user.username)
        gameController.setView(game_view)
        print("GameController instancié dans /game")
    
    user = db.session.query(UserData).filter_by(username=session["username"]).first()

    return render_template("game.html", user=user)


@main.post("/place-structure")
def place_structure():
    global gameController
    if gameController is None:
        return jsonify({"success": False, "error": "Game not initialized"}), 400

    data = request.get_json()
    x = data.get("x")
    y = data.get("y")
    struct_type = data.get("type")

    direction = data.get("direction", "up") if struct_type == "ArrowGenerator" else "up"

    success = gameController.placeStructure(struct_type, (x, y), direction)
    return jsonify({"success": success}), 200


@main.post("/remove-structure")
def remove_structure():
    global gameController
    if gameController is None:
        return jsonify({"success": False, "error": "Game not initialized"}), 400

    data = request.get_json()
    x = data.get("x")
    y = data.get("y")

    grid = gameController.getGrid()
    exists = any(s.pos == (x, y) for s in grid)

    if not exists:
        return jsonify({"success": False, "error": "No structure here"}), 200

    success = gameController.removeStructure((x, y))
    return jsonify({"success": success}), 200


@main.post("/repair-structure")
def repair_structure():
    global gameController
    if gameController is None:
        return jsonify({"success": False, "error": "Game not initialized"}), 400

    data = request.get_json()
    x = data.get("x")
    y = data.get("y")

    grid = gameController.getGrid()
    exists = any(s.pos == (x, y) for s in grid)

    if not exists:
        return jsonify({"success": False, "error": "No structure here"}), 200

    success = gameController.repairWall((x, y))
    return jsonify({"success": success}), 200


@main.post("/turn-structure")
def turn_structure():
    global gameController
    if gameController is None:
        return jsonify({"success": False, "error": "Game not initialized"}), 400

    data = request.get_json()
    x = data.get("x")
    y = data.get("y")

    grid = gameController.getGrid()
    exists = any(s.pos == (x, y) for s in grid)

    if not exists:
        return jsonify({"success": False, "error": "No structure here"}), 200

    success = gameController.turnStructure((x, y))
    return jsonify({"success": success}), 200


@main.post("/strategy")
def strategy():
    global gameController
    if gameController is None:
        return jsonify({"error": "Game not initialized"}), 400

    data = request.get_json()
    strat = data.get("strategy")

    if strat == "hard":
        gameController.setStrategy(FearStrategy())
    else:
        gameController.setStrategy(NeutralStrategy())

    return "", 204


@main.post("/start-wave")
def start_wave():
    global gameController
    if gameController is None:
        return jsonify({"error": "Game not initialized"}), 400

    if not gameController.isTreasurePlaced():
        return jsonify({"error": "Treasure not placed"}), 400

    gameController.startWave()
    return "", 204


@main.post("/save")
def save():
    global gameController
    if gameController is None:
        return jsonify({"error": "Game not initialized"}), 400

    gameController.saveGame()
    return "", 204


@main.get("/grid")
def get_grid():
    global gameController
    if gameController is None:
        return jsonify([]), 200

    grid = gameController.getGrid()

    serialized = []
    for s in grid:
        struct_data = {
            "type": s.__class__.__name__,
            "x": s.pos[0],
            "y": s.pos[1]
        }

        if isinstance(s, Wall):
            struct_data["hp"] = s.get_hp()
            struct_data["max_hp"] = s.get_max_hp()

        serialized.append(struct_data)

    return jsonify(serialized), 200





@main.get("/state")
def get_state():
    global gameController
    if gameController is None:
        return jsonify({
            "wave": 0,
            "gold": 0,
            "costs": {}
        }), 200

    return jsonify({
        "wave": gameController.getWaveNumber(),
        "gold": gameController.getGold(),
        "costs": {
            "BasicWall": gameController.getCost("BasicWall"),
            "ReinforcedWall": gameController.getCost("ReinforcedWall"),
            "FireTrap": gameController.getCost("FireTrap"),
            "ArrowGenerator": gameController.getCost("ArrowGenerator"),
            "PoisonTrap": gameController.getCost("PoisonTrap")
        }

    }), 200




@main.get("/enemies")
def get_enemies():
    global gameController

    if gameController is None:
        return jsonify({"error": "Game not initialized"}), 400
    # Récupérer les ennemis via GameManager
    enemies = gameController._model.getEnemies()

    serialized = [
        {
            "type": e.__class__.__name__,
            "x": e.getPos()[0],
            "y": e.getPos()[1],
            "state" : e.getState().__class__.__name__
        }
        for e in enemies
    ]

    return jsonify(serialized), 200

@main.get("/enemy-spawners")
def get_enemy_spawners():
    global gameController

    if gameController is None:
        return jsonify({"error": "Game not initialized"}), 400

    # Récupérer les spawners via GameManager
    spawners = gameController._model.getEnemySpawners()

    serialized = [
        {
            "x": s[0],
            "y": s[1]
        }
        for s in spawners
    ]

    return jsonify(serialized), 200

