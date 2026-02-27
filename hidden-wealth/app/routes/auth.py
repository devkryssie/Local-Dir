from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.routes.database import get_db
from app.models.user import User
from app.jwt.auth import create_access_token
from app.schemas.user import UserCreate
import bcrypt
import hashlib

router = APIRouter(prefix="/auth")


# ✅ SIMPLE LOCAL HASH (NO security.py)
def hash_password(password: str) -> str:
    sha = hashlib.sha256(password.encode()).digest()
    return bcrypt.hashpw(sha, bcrypt.gensalt()).decode()


def verify_password(password: str, hashed: str) -> bool:
    sha = hashlib.sha256(password.encode()).digest()
    return bcrypt.checkpw(sha, hashed.encode())


@router.post("/register")
def register(user: UserCreate, db: Session = Depends(get_db)):

    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(400, "User exists")

    new_user = User(
        email=user.email,
        password=hash_password(user.password)  # ✅ FIXED COLUMN NAME
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "Registered"}


@router.post("/login")
def login(user: UserCreate, db: Session = Depends(get_db)):

    db_user = db.query(User).filter(User.email == user.email).first()

    if not db_user:
        raise HTTPException(401, "Invalid credentials")

    if not verify_password(user.password, db_user.password):
        raise HTTPException(401, "Invalid credentials")

    token = create_access_token({"sub": str(db_user.id)})

    return {"access_token": token}

