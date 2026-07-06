from flask_wtf import FlaskForm
from wtforms import BooleanField, PasswordField, StringField, SubmitField
from wtforms.validators import DataRequired, Length


class LoginForm(FlaskForm):
    username = StringField(
        "Username or Email",
        validators=[DataRequired(message="Username is required."), Length(min=3, max=80)],
    )
    password = PasswordField(
        "Password",
        validators=[DataRequired(message="Password is required."), Length(min=8, max=128)],
    )
    remember_me = BooleanField("Remember me")
    submit = SubmitField("Sign In")
