from database.init_db import db


class LearningProgress(db.Model):

    __tablename__ = "learning_progress"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    student_name = db.Column(
        db.String(100),
        nullable=False
    )

    subject = db.Column(
        db.String(100),
        nullable=False
    )

    progress = db.Column(
        db.Integer,
        default=0
    )

    completed_materials = db.Column(
        db.Integer,
        default=0
    )

    completed_quizzes = db.Column(
        db.Integer,
        default=0
    )

    total_study_hours = db.Column(
        db.Integer,
        default=0
    )

    average_score = db.Column(
        db.Integer,
        default=0
    )

    current_level = db.Column(
        db.String(50),
        default="Beginner"
    )

    last_activity = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    created_at = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )

    # ==========================
    # UPDATE PROGRESS
    # ==========================

    def update_progress(
        self,
        new_progress,
        quiz_score
    ):

        self.progress = new_progress
        self.average_score = quiz_score

        if self.progress >= 80:
            self.current_level = "Advanced"

        elif self.progress >= 50:
            self.current_level = "Intermediate"

        else:
            self.current_level = "Beginner"

    # ==========================
    # CONVERT TO JSON
    # ==========================

    def to_dict(self):

        return {
            "id": self.id,
            "student_name": self.student_name,
            "subject": self.subject,
            "progress": self.progress,
            "completed_materials": self.completed_materials,
            "completed_quizzes": self.completed_quizzes,
            "total_study_hours": self.total_study_hours,
            "average_score": self.average_score,
            "current_level": self.current_level
        }

    # ==========================
    # DISPLAY OBJECT
    # ==========================

    def __repr__(self):
        return f"<LearningProgress {self.student_name}>"