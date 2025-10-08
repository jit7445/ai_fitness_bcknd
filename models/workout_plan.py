from pydantic import BaseModel, Field
from typing import Optional, List

class WorkoutPlanBase(BaseModel):
    user_id: str
    plan_name: str
    goal: str  
    duration_weeks: int
    sessions_per_week: int
    intensity_level: str  
    total_duration_minutes: int
    equipment_needed: Optional[List[str]] = None
    notes: Optional[str] = None

class WorkoutPlanCreate(WorkoutPlanBase):
    plan_name: str = Field(..., min_length=3)
    duration_weeks: int = Field(..., gt=0)
    sessions_per_week: int = Field(..., gt=0, le=7)
    total_duration_minutes: int = Field(..., gt=0)

class WorkoutPlanOut(WorkoutPlanBase):
    id: Optional[str]
