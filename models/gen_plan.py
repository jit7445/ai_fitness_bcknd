from pydantic import BaseModel, Field
from typing import Optional

class GenPlanInput(BaseModel):
    user_id: str
    name: str = Field(..., description="User's name")
    age: int = Field(..., ge=0, description="User's age")
    gender: str = Field(..., description="User's gender")
    height: float = Field(..., ge=0, description="User's height in cm")
    weight: float = Field(..., ge=0, description="User's weight in kg")
    fitness_goal: str = Field(..., description="User's fitness goal (e.g., muscle_gain, weight_loss)")
    activity_level: Optional[str] = Field(None, description="User's activity level (optional)")
    terms: bool = Field(..., description="Whether the user accepted the terms")
