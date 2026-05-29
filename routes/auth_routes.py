from flask import Blueprint, render_template, request, redirect, url_for

auth = Blueprint("auth", __name__)

# =========================
# LOGIN
# =========================

@auth.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form.get("email")
        password = request.form.get("password")

        # sementara langsung masuk dashboard
        return redirect(url_for("dashboard.dashboard_page"))

    return render_template("login.html")


# =========================
# REGISTER
# =========================

@auth.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        username = request.form.get("username")
        email = request.form.get("email")
        password = request.form.get("password")

        return redirect(url_for("auth.login"))

    return render_template("register.html")