from fastapi import APIRouter, HTTPException
from config.db import workout_plan_collection
from models.workout_plan import WorkoutPlanCreate, WorkoutPlanOut

workout_plan = APIRouter()

@workout_plan.post("/create", response_model=WorkoutPlanOut)
def create_workout_plan(plan_data: WorkoutPlanCreate):
    plan_dict = plan_data.dict()
    result = workout_plan_collection.insert_one(plan_dict)
    plan_dict["id"] = str(result.inserted_id)
    return plan_dict


@workout_plan.get("/user/{user_id}", response_model=list[WorkoutPlanOut])
def get_workout_plans(user_id: str):
    plans = list(workout_plan_collection.find({"user_id": user_id}))
    if not plans:
        raise HTTPException(status_code=404, detail="No workout plans found for this user")
    for p in plans:
        p["id"] = str(p["_id"])
        del p["_id"]
    return plans


@workout_plan.get("/{plan_id}", response_model=WorkoutPlanOut)
def get_workout_plan(plan_id: str):
    plan = workout_plan_collection.find_one({"_id": plan_id})
    if not plan:
        raise HTTPException(status_code=404, detail="Workout plan not found")
    plan["id"] = str(plan["_id"])
    del plan["_id"]
    return plan


@workout_plan.delete("/{plan_id}")
def delete_workout_plan(plan_id: str):
    result = workout_plan_collection.delete_one({"_id": plan_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Workout plan not found")
    return {"message": "Workout plan deleted successfully"}
