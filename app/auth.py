from flask import request
from flask_login import login_user
from app.models import User
from app import bcrypt, db


# ✅ LOGIN FUNCTION
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    user = User.query.filter_by(username=username).first()

    if user and bcrypt.check_password_hash(user.password, password):
        login_user(user)
        return True
    return False


# ✅ REGISTER FUNCTION (THIS WAS MISSING ❗)
def register(username, password):
    hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

    user = User(username=username, password=hashed_password)

    db.session.add(user)
    db.session.commit()