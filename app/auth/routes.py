from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from app.database import SessionLocal
from app import models, schemas
from app.auth.utils import hash_password, verify_password
from app.auth.jwt_handler import create_access_token
from app.auth.otp import generate_otp, otp_timestamp
from app.auth.email_service import send_email

router = APIRouter(prefix="/auth", tags=["Auth"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/signup")
def signup(user: schemas.SignupSchema, db: Session = Depends(get_db)):
    if db.query(models.User).filter(models.User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = models.User(
        email=user.email,
        phone=user.phone,
        hashed_password=hash_password(user.password),
        role=user.role
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"message": "User registered successfully"}

@router.post("/login")
def login(user: schemas.LoginSchema, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()

    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token({
        "sub": db_user.email,
        "role": db_user.role
    })

    return {"access_token": token}

@router.post("/forgot-password")
async def forgot_password(data: schemas.ForgotPasswordSchema, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == data.email).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    otp = generate_otp()
    user.otp = otp
    user.otp_created_at = otp_timestamp()
    db.commit()

    await send_email(user.email, otp)

    return {"message": "OTP sent to email"}

@router.post("/reset-password")
def reset_password(data: schemas.ResetPasswordSchema, db: Session = Depends(get_db)):
    user = db.query(models.User).filter(models.User.email == data.email).first()

    if not user or user.otp != data.otp:
        raise HTTPException(status_code=400, detail="Invalid OTP")

    if datetime.utcnow() - user.otp_created_at > timedelta(minutes=5):
        raise HTTPException(status_code=400, detail="OTP expired")

    user.hashed_password = hash_password(data.new_password)
    user.otp = None
    user.otp_created_at = None
    db.commit()

    return {"message": "Password reset successful"}
