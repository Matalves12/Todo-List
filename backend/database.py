from pymongo import MongoClient
import os

def get_db():
    uri = os.environ.get("MONGO_URI", "mongodb://localhost:27017/")
    client = MongoClient(uri)
    db = client["todo_app_db"]
    return db
