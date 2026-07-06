from datetime import datetime

from flask import Blueprint, flash, redirect, render_template, request, session, url_for
from flask_login import current_user, login_required

from auth import authenticate_user, logout_current_user
from extensions import db, limiter
from forms import LoginForm
from models import User

main_bp = Blueprint("main", __name__)


@main_bp.route("/", methods=["GET"])
def index():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))
    return redirect(url_for("main.login"))


@main_bp.route("/login", methods=["GET", "POST"])
@limiter.limit("10 per minute")
def login():
    if current_user.is_authenticated:
        return redirect(url_for("main.dashboard"))

    form = LoginForm()
    if form.validate_on_submit():
        if authenticate_user(form):
            return redirect(url_for("main.dashboard"))

    return render_template("login.html", form=form)


@main_bp.route("/dashboard")
@login_required
def dashboard():
    return render_template(
        "dashboard.html",
        user=current_user,
        current_date=datetime.utcnow().strftime("%A, %B %d, %Y"),
        current_time=datetime.utcnow().strftime("%I:%M %p"),
    )


@main_bp.route("/logout")
@login_required
def logout():
    return logout_current_user()
