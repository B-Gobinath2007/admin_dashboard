from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, logout_user
from app.auth import login

main = Blueprint('main', __name__)

@main.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        if login():
            return redirect(url_for('main.dashboard'))
        else:
            flash("Invalid credentials")

    return render_template("login.html")


@main.route("/dashboard")
@login_required
def dashboard():
    return render_template("dashboard.html")


@main.route("/logout")
def logout():
    logout_user()
    return redirect(url_for('main.home'))