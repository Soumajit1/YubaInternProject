from flask import Flask, redirect, url_for
from config import Config
from database.db import init_db
from routes.auth import auth_bp

def create_app():
    """Application factory for the mini authentication module."""
    app = Flask(__name__)
    app.config.from_object(Config)

    init_db()
    app.register_blueprint(auth_bp)

    @app.route("/")
    def index():
        return redirect(url_for("auth.dashboard"))

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
