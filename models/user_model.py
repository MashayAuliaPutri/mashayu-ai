from database.init_db import db
from werkzeug.security import generate_password_hash, check_password_hash


class User(db.Model):

    __tablename__ = "users"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    username = db.Column(
        db.String(100),
        nullable=False
    )

    email = db.Column(
        db.String(150),
        unique=True,
        nullable=False
    )

    password = db.Column(
        db.String(255),
        nullable=False
    )

    profile_image = db.Column(
        db.String(255),
        default="default.png"
    )

    learning_style = db.Column(
        db.String(100),
        default="Visual"
    )

    level = db.Column(
        db.String(50),
        default="Beginner"
    )

    total_score = db.Column(
        db.Integer,
        default=0
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    updated_at = db.Column(
        db.DateTime,
        server_default=db.func.now(),
        onupdate=db.func.now()
    )

    # ==========================
    # PASSWORD HASH
    # ==========================

    def set_password(self, password):
        self.password = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(
            self.password,
            password
        )

    # ==========================
    # CONVERT TO JSON
    # ==========================

    def to_dict(self):

        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "profile_image": self.profile_image,
            "learning_style": self.learning_style,
            "level": self.level,
            "total_score": self.total_score
        }

    # ==========================
    # DISPLAY OBJECT
    # ==========================

    def __repr__(self):
        return f"<User {self.username}>"