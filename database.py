import os
from dotenv import load_dotenv
from motor.motor_asyncio import AsyncIOMotorClient
from fastapi import FastAPI

load_dotenv()

MONGO_URL = os.getenv("MONGO_URL", "mongodb://localhost:27017")
DB_NAME = os.getenv("DB_NAME", "todo_db")

async def connect_to_db(app: FastAPI):
    """Connect to the database and store the client and db object in the app state."""
    app.state.mongodb_client = AsyncIOMotorClient(MONGO_URL)
    app.state.db = app.state.mongodb_client[DB_NAME]
    print("Connected to MongoDB.")

async def close_db_connection(app: FastAPI):
    """Close the database connection."""
    app.state.mongodb_client.close()
    print("Closed MongoDB connection.")

def get_db(app: FastAPI):
    """Get the database object from the app state."""
    if hasattr(app.state, "db"):
        return app.state.db
    raise RuntimeError("Database not connected. Call connect_to_db on startup.")