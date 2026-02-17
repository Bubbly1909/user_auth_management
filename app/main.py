from fastapi import FastAPI
from app.database import engine, Base
from app.auth.routes import router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Authentication Service")

app.include_router(router)
