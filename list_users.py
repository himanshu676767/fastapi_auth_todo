from database import SessionLocal
from models import User

# Create a DB session
db = SessionLocal()

# Query all users
users = db.query(User).all()

# Print users
if not users:
    print("No users found in the database.")
else:
    for user in users:
        print(f"ID: {user.id}, Username: {user.username}, Email: {user.email}")

db.close()
