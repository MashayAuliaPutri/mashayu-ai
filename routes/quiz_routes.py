from flask import Blueprint
from flask import render_template
from flask import jsonify
from flask import request

quiz = Blueprint(
    "quiz",
    __name__
)

# ==========================================
# QUIZ PAGE
# ==========================================

@quiz.route("/quiz")
def quiz_page():

    return render_template(
        "quiz.html"
    )


# ==========================================
# QUIZ API
# ==========================================

@quiz.route("/api/quiz")
def get_quiz():

    questions = [

        {
            "question":
            "Apa fungsi print() di Python?",

            "options": [
                "Menampilkan Output",
                "Menghapus Data",
                "Menutup Program",
                "Membuat Variabel"
            ],

            "answer":
            "Menampilkan Output"
        },

        {
            "question":
            "Simbol komentar Python?",

            "options": [
                "//",
                "#",
                "<!-- -->",
                "**"
            ],

            "answer":
            "#"
        },

        {
            "question":
            "Tipe data angka bulat?",

            "options": [
                "string",
                "float",
                "integer",
                "boolean"
            ],

            "answer":
            "integer"
        }

    ]

    return jsonify(
        questions
    )