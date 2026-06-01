from flask import Blueprint, request, jsonify, render_template

from services.ai_service import generate_quiz

ai = Blueprint("ai", __name__)

# ==========================
# HALAMAN AI ASSISTANT
# ==========================

@ai.route("/ai")
def ai_page():

    return render_template("ai.html")


# ==========================
# GENERATE QUIZ AI
# ==========================

@ai.route("/generate-quiz", methods=["POST"])
def ai_quiz():

    topic = request.json["topic"]

    result = generate_quiz(topic)

    return jsonify({
        "quiz": result
    })