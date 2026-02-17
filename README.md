User Authentication & Management API

A secure User Authentication system built using FastAPI, featuring:
 User Signup
 Login with JWT
 Password Hashing (bcrypt)
 Role-based Access
 Email Sending Support
 Protected Routes

## Tech Stack

FastAPI
Uvicorn
PostgreSQL / SQLite
SQLAlchemy
Passlib (bcrypt)
Python-Jose (JWT)
FastAPI-Mail
Pydantic

## Authentication Flow
1. User Registration

POST /auth/signup

{
  "email": "user@example.com",
  "phone": "9876543210",
  "password": "StrongPass@123",
  "role": "Admin"
}

 2. Login

POST /auth/login

{
  "email": "user@example.com",
  "password": "StrongPass@123"
}


Response:

{
  "access_token": "jwt_token_here"
}

 3. Forgot Password (Send OTP)

POST /auth/forgot-password

{
  "email": "user@example.com"
}


OTP will be sent to registered email.

 4. Reset Password

POST /auth/reset-password

{
  "email": "user@example.com",
  "otp": "123456",
  "new_password": "NewPass@123"
}