from flask import Flask
from flask_cors import CORS
from dotenv import load_dotenv
import os

# ==========================================
# LOAD ENV
# ==========================================

load_dotenv()

# ==========================================
# IMPORT DATABASE
# ==========================================

from database.init_db import db

# ==========================================
# IMPORT BLUEPRINTS
# ==========================================

from routes.auth_routes import auth
from routes.dashboard_routes import dashboard
from routes.quiz_routes import quiz
from routes.ai_routes import ai

# ==========================================
# CREATE FLASK APP
# ==========================================

app = Flask(
    __name__,
    template_folder="templates",
    static_folder="static"
)

# ==========================================
# CONFIGURATION
# ==========================================

app.config["SECRET_KEY"] = os.getenv(
    "SECRET_KEY",
    "mashayu_secret_key"
)

# ==========================================
# DATABASE CONFIG
# ==========================================

app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///db.sqlite3"

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# ==========================================
# INIT DATABASE
# ==========================================

db.init_app(app)

# ==========================================
# ENABLE CORS
# ==========================================

CORS(app)

# ==========================================
# REGISTER BLUEPRINTS
# ==========================================

app.register_blueprint(auth)

app.register_blueprint(dashboard)

app.register_blueprint(quiz)

app.register_blueprint(ai)

# ==========================================
# IMPORT MODELS
# ==========================================

from models.user_model import User
from models.quiz_model import Quiz
from models.learning_model import LearningProgress

# ==========================================
# CREATE DATABASE TABLES
# ==========================================

with app.app_context():

    db.create_all()

    print("Database berhasil dibuat!")

# ==========================================
# RUN FLASK SERVER
# ==========================================

if __name__ == "__main__":

    print("MASHAYU AI SERVER RUNNING 🚀")

    app.run(
        debug=True,
        host="0.0.0.0",
        port=5000
    )