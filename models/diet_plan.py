from pydantic import BaseModel, Field
from typing import Optional, List

class DietPlanBase(BaseModel):
    user_id: str = Field(..., description="Reference ID of the user")
    grams: float = Field(..., ge=0, description="Total grams of food in the plan")
    calories: float = Field(..., ge=0, description="Total calories per portion")
    protein: float = Field(..., ge=0, description="Protein content in grams")
    category: List[str] = Field(..., description="List of food categories (e.g., breakfast, lunch)")
    food_items: List[str] = Field(..., description="List of food items included in the plan")

class DietPlanCreate(DietPlanBase):
    """Schema for creating a new diet plan"""
    pass

class DietPlanOut(DietPlanBase):
    id: Optional[str] = Field(None, alias="_id", description="Unique ID of the diet plan")

    class Config:
        orm_mode = True
        populate_by_name = True
