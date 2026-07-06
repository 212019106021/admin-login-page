# Admin Portal

A production-ready Flask admin authentication system with secure login, session management, password hashing, CSRF protection, remember-me support, and an administrative dashboard.

## Features

- Secure authentication with Flask-Login and Flask-Bcrypt
- CSRF protection with Flask-WTF
- Login rate limiting
- Session timeout after inactivity
- SQLite database with SQLAlchemy ORM
- Bootstrap 5 responsive UI
- Default administrator account: admin / Admin@123

## Installation

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\\Scripts\\activate
pip install -r requirements.txt
flask db init
flask db migrate
flask db upgrade
python app.py
```

## Security Notes

- Keep the secret key in a production environment variable.
- Use HTTPS in production.
- Change the default admin password immediately.
