from flask import Blueprint, request, jsonify

from services.ai_service import generate_quiz

ai = Blueprint("ai", __name__)

@ai.route("/generate-quiz", methods=["POST"])
def ai_quiz():

    topic = request.json["topic"]

    result = generate_quiz(topic)

    return jsonify({
        "quiz": result
    })