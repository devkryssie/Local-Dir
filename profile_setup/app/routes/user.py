from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Form, status
from sqlalchemy.orm import Session
from app.models.user import User
from .database import get_db
from app.auth.jwt import create_token, verify_access_token
import bcrypt
import aiofiles
import os

router = APIRouter(prefix="/user", tags=["User"])


PROFILE_DIR = "static/profile"
os.makedirs(PROFILE_DIR, exist_ok=True)  
MAX_FILE_SIZE = 5_000_000  
ALLOWED_EXTENSIONS = ["jpg", "jpeg", "png"]


@router.post("/register")
def register(
    name: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    
    if db.query(User).filter(User.email == email).first():
        raise HTTPException(status_code=400, detail="Email already exists")

    
    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

    
    new_user = User(name=name, email=email, password=hashed)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User registered successfully", "id": new_user.id}

@router.post("/login")
def login(
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.email == email).first()
    if not user or not bcrypt.checkpw(password.encode(), user.password.encode()):
        raise HTTPException(status_code=401, detail="Invalid login credentials")

    
    claims = {
        "sub": str(user.id),
        "email": user.email,
        "user_id": str(user.id)
    }

    
    access_token = create_token(claims)

    return {"access_token": access_token, "token_type": "bearer"}

# --- Upload Profile Image ---
@router.post("/upload-image")
async def upload_image(
    token: str = Form(...),
    image: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    #  Verify token
    try:
        payload = verify_access_token(token)
        user_id = int(payload.get("sub"))
    except Exception:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    #  Get user
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Check file extension
    file_ext = image.filename.split(".")[-1].lower()
    if file_ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Invalid file extension")

    # Read file and check size
    content = await image.read()
    if len(content) > MAX_FILE_SIZE:  
        raise HTTPException(status_code=400, detail="File too large, max 5MB")

    #  Save file
    file_name = f"{user.id}.{file_ext}"
    file_path = os.path.join(PROFILE_DIR, file_name)

    async with aiofiles.open(file_path, "wb") as f:
        await f.write(content)

    # Update user record
    user.image_url = file_path
    db.commit()

    return {
        "message": "Upload successful",
        "image_url": file_path
    }

