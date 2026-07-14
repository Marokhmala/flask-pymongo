from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["movies_db"]

movies_collection = db["movies"]