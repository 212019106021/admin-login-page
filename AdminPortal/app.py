from datetime import datetime

from flask import Flask, flash, redirect, request, session, url_for
from flask_login import current_user, logout_user

from auth import configure_login_manager
from config import Config
from extensions import bcrypt, csrf, db, limiter, login_manager, migrate
from models import User
from routes import main_bp


def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)
    app.config.from_pyfile("config.py", silent=True)

    db.init_app(app)
    login_manager.init_app(app)
    bcrypt.init_app(app)
    csrf.init_app(app)
    limiter.init_app(app)
    migrate.init_app(app, db)

    configure_login_manager(app, login_manager)
    app.register_blueprint(main_bp)

    with app.app_context():
        db.create_all()
        create_default_admin()

    @app.before_request
    def enforce_session_timeout():
        if current_user.is_authenticated:
            last_seen = session.get("last_seen")
            now = datetime.utcnow().timestamp()
            if last_seen is None:
                session["last_seen"] = now
            elif now - float(last_seen) > app.config["SESSION_TIMEOUT_SECONDS"]:
                logout_user()
                session.clear()
                flash("Your session expired due to inactivity. Please log in again.", "warning")
                return redirect(url_for("main.login"))
            else:
                session["last_seen"] = now

    return app


def create_default_admin():
    admin = User.query.filter_by(username="admin").first()
    if admin is None:
        admin = User(
            username="admin",
            email="admin@example.com",
            role="Administrator",
            is_active=True,
        )
        admin.set_password("Admin@123")
        db.session.add(admin)
        db.session.commit()


app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=app.config["DEBUG"])
