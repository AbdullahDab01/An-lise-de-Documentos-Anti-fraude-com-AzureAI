from flask import Flask
from dotenv import load_dotenv

from routes.api import api_bp


def create_app() -> Flask:
    """Cria a aplicação Flask e registra blueprints."""
    load_dotenv()
    app = Flask(__name__)
    app.register_blueprint(api_bp)
    return app


def main() -> None:
    """Executa o servidor em modo desenvolvimento."""
    app = create_app()
    app.run(debug=True)


if __name__ == "__main__":
    main()
