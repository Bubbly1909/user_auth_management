from pydantic import BaseModel, EmailStr, Field

PHONE_REGEX = r"^[6-9]\d{9}$"

class SignupSchema(BaseModel):
    email: EmailStr
    phone: str = Field(..., pattern=PHONE_REGEX)
    password: str
    role: str

class LoginSchema(BaseModel):
    email: EmailStr
    password: str

class ForgotPasswordSchema(BaseModel):
    email: EmailStr

class ResetPasswordSchema(BaseModel):
    email: EmailStr
    otp: str
    new_password: str
