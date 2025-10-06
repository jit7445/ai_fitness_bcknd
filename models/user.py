from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)
    age: int
    gender: str
    height: float
    weight: float
    activity_level: str
    goal: str
    food_preference: str
    budget: float

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserOut(BaseModel):
    id: Optional[str]
    email: EmailStr
    age: int
    gender: str
    height: float
    weight: float
    activity_level: str
    goal: str
    food_preference: str
    budget: float