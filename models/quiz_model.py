from database.init_db import db


class Quiz(db.Model):

    __tablename__ = "quizzes"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    topic = db.Column(
        db.String(100),
        nullable=False
    )

    question = db.Column(
        db.Text,
        nullable=False
    )

    option_a = db.Column(
        db.String(255),
        nullable=False
    )

    option_b = db.Column(
        db.String(255),
        nullable=False
    )

    option_c = db.Column(
        db.String(255),
        nullable=False
    )

    option_d = db.Column(
        db.String(255),
        nullable=False
    )

    correct_answer = db.Column(
        db.String(255),
        nullable=False
    )

    difficulty = db.Column(
        db.String(50),
        default="Easy"
    )

    score = db.Column(
        db.Integer,
        default=10
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    # ==========================
    # CONVERT TO JSON
    # ==========================

    def to_dict(self):

        return {
            "id": self.id,
            "topic": self.topic,
            "question": self.question,
            "options": [
                self.option_a,
                self.option_b,
                self.option_c,
                self.option_d
            ],
            "correct_answer": self.correct_answer,
            "difficulty": self.difficulty,
            "score": self.score
        }

    # ==========================
    # DISPLAY OBJECT
    # ==========================

    def __repr__(self):
        return f"<Quiz {self.topic}>"