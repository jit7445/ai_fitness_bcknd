from pydantic import BaseModel, Field
from typing import Optional, List

class DietPlanBase(BaseModel):
    user_id: str
    plan_name: str
    total_calories: float
    protein: float
    carbs: float
    fats: float
    meals_per_day: int
    duration_days: int
    notes: Optional[str] = None

class DietPlanCreate(DietPlanBase):
    # additional validation rules if needed
    plan_name: str = Field(..., min_length=3)
    total_calories: float = Field(..., gt=0)
    duration_days: int = Field(..., gt=0)

class DietPlanOut(DietPlanBase):
    id: Optional[str]
