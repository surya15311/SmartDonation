
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from config.database import db, check_database_connection

app = FastAPI(
    title="SmartDonation API",
    description="Food Waste Prediction and Smart Donation Platform",
    version="1.0"
)

# Allow React frontend to access the backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/")
def home():
    return {
        "message": "Welcome to SmartDonation",
        "status": "Running"
    }

@app.get("/db-test")
def database_test():

    if check_database_connection():

        db.connection_test.update_one(
            {"project": "SmartDonation"},
            {"$set": {"status": "Connected"}},
            upsert=True
        )

        return {
            "message": "MongoDB connected successfully",
            "database": db.name
        }

    return {
        "message": "MongoDB connection failed"
    }
