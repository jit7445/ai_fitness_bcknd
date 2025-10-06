from fastapi import APIRouter, HTTPException
from config.db import collection
from models.user import UserCreate, UserLogin, UserOut
from pymongo.errors import DuplicateKeyError

user = APIRouter()

@user.post("/register", response_model=UserOut)
async def register_user(user_data: UserCreate):
    if collection.find_one({"email": user_data.email}):
        raise HTTPException(status_code=400, detail="Email already registered")
    user_dict = user_data.dict()
    result = collection.insert_one(user_dict)
    user_dict["id"] = str(result.inserted_id)
    return user_dict

@user.post("/login")
async def login_user(login_data: UserLogin):
    user = collection.find_one({"email": login_data.email, "password": login_data.password})
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    user["id"] = str(user["_id"])
    del user["_id"]
    return user


