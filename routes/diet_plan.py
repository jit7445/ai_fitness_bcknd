from fastapi import APIRouter, HTTPException
from config.db import diet_plan_collection
from models.diet_plan import DietPlanCreate, DietPlanOut

diet_plan = APIRouter()

@diet_plan.post("/create", response_model=DietPlanOut)
def create_diet_plan(plan_data: DietPlanCreate):
    plan_dict = plan_data.dict()
    result = diet_plan_collection.insert_one(plan_dict)
    plan_dict["id"] = str(result.inserted_id)
    return plan_dict


@diet_plan.get("/user/{user_id}", response_model=list[DietPlanOut])
def get_diet_plans(user_id: str):
    plans = list(diet_plan_collection.find({"user_id": user_id}))
    if not plans:
        raise HTTPException(status_code=404, detail="No diet plans found for this user")
    for p in plans:
        p["id"] = str(p["_id"])
        del p["_id"]
    return plans


@diet_plan.get("/{plan_id}", response_model=DietPlanOut)
def get_diet_plan(plan_id: str):
    plan = diet_plan_collection.find_one({"_id": plan_id})
    if not plan:
        raise HTTPException(status_code=404, detail="Diet plan not found")
    plan["id"] = str(plan["_id"])
    del plan["_id"]
    return plan


@diet_plan.delete("/{plan_id}")
def delete_diet_plan(plan_id: str):
    result = diet_plan_collection.delete_one({"_id": plan_id})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Diet plan not found")
    return {"message": "Diet plan deleted successfully"}
