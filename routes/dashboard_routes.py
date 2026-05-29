from flask import Blueprint, render_template

dashboard = Blueprint("dashboard", __name__)

# =========================
# DASHBOARD
# =========================

@dashboard.route("/dashboard")
def dashboard_page():

    return render_template("dashboard.html")

# =========================
# SMART LEARNING
# =========================

@dashboard.route("/learning")
def learning_page():

    return render_template("learning.html")

# =========================
# PROGRESS
# =========================

@dashboard.route("/progress")
def progress_page():

    return render_template("progress.html")