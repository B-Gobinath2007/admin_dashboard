from app import create_app
from app.auth import register

app = create_app()

with app.app_context():
    register("admin", "admin123")
    print("✅ Admin user created!")