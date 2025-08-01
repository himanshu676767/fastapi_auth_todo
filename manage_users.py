from database import SessionLocal
from models import User
from utils import get_password_hash  # Assuming you have password hashing

db = SessionLocal()

# Check if user exists
username = "himanshu"
email = "himanshuoo@example.com"
password = "passhim"

user = db.query(User).filter(User.username == username).first()

if user:
    print(f"User '{username}' already exists (ID: {user.id}).")
else:
    # Create a new user
    new_user = User(
        username=username,
        email=email,
        password=get_password_hash(password)  # hash the password
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    print(f"✅ User '{username}' created successfully with ID: {new_user.id}")

db.close()
