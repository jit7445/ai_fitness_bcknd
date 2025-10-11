from fastapi import APIRouter, HTTPException
from bson import ObjectId
from config.db import user_collection
from models.user import UserCreate, UserLogin, UserOut

user = APIRouter()

# --- Register ---
@user.post("/register", response_model=UserOut)
async def register_user(user_data: UserCreate):
    if user_collection.find_one({"email": user_data.email}):
        raise HTTPException(status_code=400, detail="Email already registered")
    
    user_dict = user_data.dict()
    result = user_collection.insert_one(user_dict)
    
    return {
        "id": str(result.inserted_id),
        "username": user_data.username,
        "email": user_data.email
    }

# --- Login ---
@user.post("/login", response_model=UserOut)
async def login_user(login_data: UserLogin):
    user_record = user_collection.find_one({
        "email": login_data.email,
        "password": login_data.password
    })
    if not user_record:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    return {
        "id": str(user_record["_id"]),
        "username": user_record["username"],
        "email": user_record["email"]
    }

# --- Get User by ID ---
@user.get("/{user_id}", response_model=UserOut)
async def get_user(user_id: str):
    try:
        obj_id = ObjectId(user_id)
    except:
        raise HTTPException(status_code=400, detail="Invalid user ID")
    
    user_record = user_collection.find_one({"_id": obj_id})
    if not user_record:
        raise HTTPException(status_code=404, detail="User not found")
    
    return {
        "id": str(user_record["_id"]),
        "username": user_record["username"],
        "email": user_record["email"]
    }
