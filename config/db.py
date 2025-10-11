from pymongo import MongoClient
from pymongo.server_api import ServerApi
import certifi
import os
from dotenv import load_dotenv
load_dotenv()
uri = os.getenv("Mongo_db_url")
client = MongoClient(uri, tlsCAFile=certifi.where(), server_api=ServerApi("1"))
db = client["fitness_nutrition_app"]

user_collection = db["users"]
diet_plan_collection = db["diet_plans"]
workout_plan_collection = db["workout_plans"]
gen_plan_collection = db["gen_plans"]

def obj_id_to_str(doc):
    """Convert MongoDB ObjectId to string for API responses"""
    if doc and "_id" in doc:
        doc["id"] = str(doc["_id"])
        del doc["_id"]
    return doc
