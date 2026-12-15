from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.models import User, Category, Transaction
from app.routers.transaction import router as transaction_router
from app.routers.auth import router as auth_router
from fastapi.security import HTTPBearer


app = FastAPI(
    title="Expense Tracker API",
    description="Backend API for managing income and expenses",
    version="1.0.0",
    swagger_ui_init_oauth=None
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(transaction_router)
app.include_router(auth_router)

@app.get("/")
def home():
    return {
        "message": "Welcome to Expense Tracker API",
        "status": "Running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "database": "connected",
        "models": ["User", "Category", "Transaction"]
    }
