# Point d'entrée Flask - Initialisation et configuration
from . import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
