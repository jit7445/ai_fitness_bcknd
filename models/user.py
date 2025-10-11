from pydantic import BaseModel, EmailStr, Field

# Input model for user registration
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str = Field(..., min_length=6)

# Input model for login
class UserLogin(BaseModel):
    email: EmailStr
    password: str

# Output model for user responses (id included, no password)
class UserOut(BaseModel):
    id: str
    username: str
    email: EmailStr
