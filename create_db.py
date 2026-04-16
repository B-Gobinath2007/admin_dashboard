from app import create_app, db

# ✅ IMPORT MODELS (THIS IS THE FIX)
from app.models import User

app = create_app()

with app.app_context():
    db.create_all()
    print("✅ Database + tables created successfully!")