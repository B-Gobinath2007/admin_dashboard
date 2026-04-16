import re
from flask import flash
from datetime import datetime

# ✅ Validate username (only letters & numbers)
def validate_username(username):
    if not username:
        return False, "Username cannot be empty"

    if not re.match("^[a-zA-Z0-9_]+$", username):
        return False, "Username must contain only letters, numbers, and underscore"

    if len(username) < 4:
        return False, "Username must be at least 4 characters long"

    return True, ""


# ✅ Validate password (basic security)
def validate_password(password):
    if len(password) < 6:
        return False, "Password must be at least 6 characters long"

    if not re.search("[A-Z]", password):
        return False, "Password must contain at least one uppercase letter"

    if not re.search("[a-z]", password):
        return False, "Password must contain at least one lowercase letter"

    if not re.search("[0-9]", password):
        return False, "Password must contain at least one number"

    return True, ""


# ✅ Flash message helper
def flash_message(message, category="info"):
    flash(message, category)


# ✅ Get current time (for logs)
def current_time():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ✅ Simple login attempt limiter (basic protection)
login_attempts = {}

def check_login_attempts(username):
    attempts = login_attempts.get(username, 0)

    if attempts >= 5:
        return False, "Too many login attempts. Try again later."

    return True, ""


def record_failed_attempt(username):
    login_attempts[username] = login_attempts.get(username, 0) + 1


def reset_attempts(username):
    if username in login_attempts:
        del login_attempts[username]