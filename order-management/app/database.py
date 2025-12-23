from pymongo import MongoClient
# from app.config import settings


MONGO_URL = "mongodb://admin:admin123@localhost:27017"

client = MongoClient(MONGO_URL)
master_db = client["master_db"]