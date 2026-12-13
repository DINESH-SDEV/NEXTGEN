import backend.main
from backend.database import SessionLocal
from backend.models.user import User
from backend.security import hash_password

db = SessionLocal()
email = input("Admin email: ")
password = input("Admin password: ")
db.add(User(name="Admin", email=email, hashed_password=hash_password(password), role="admin"))
db.commit()
print("Admin created")