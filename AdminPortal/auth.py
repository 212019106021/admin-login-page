from datetime import datetime

from flask import flash, redirect, request, session, url_for
from flask_login import LoginManager, login_user, logout_user

from extensions import db
from models import User


def configure_login_manager(app, login_manager: LoginManager):
    login_manager.login_view = "main.login"
    login_manager.login_message = "Please sign in to access this page."
    login_manager.login_message_category = "info"

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))


def authenticate_user(form):
    identifier = form.username.data.strip()
    password = form.password.data

    user = User.query.filter((User.username == identifier) | (User.email == identifier)).first()
    if user and user.is_active and user.check_password(password):
        user.last_login = datetime.utcnow()
        db.session.commit()
        login_user(user, remember=form.remember_me.data)
        session["last_seen"] = datetime.utcnow().timestamp()
        flash("Welcome back!", "success")
        return True

    flash("Invalid username or password.", "danger")
    return False


def logout_current_user():
    logout_user()
    session.clear()
    flash("You have been logged out.", "info")
    return redirect(url_for("main.login"))
