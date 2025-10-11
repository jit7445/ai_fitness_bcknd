from fastapi import APIRouter, HTTPException
from config.db import diet_plan_collection
from models.diet_plan import DietPlanOut
from models.gen_plan import GenPlanInput
from services.health_utils import get_fitness_summary
import requests
import traceback

diet_plan = APIRouter()

ML_MODEL_URL = "https://your-ml-server.com/api/generate_diet"


@diet_plan.post("/gen_plan", response_model=DietPlanOut)
def create_diet_plan(plan_data: GenPlanInput):
    try:
        # STEP 1: Extract and validate input data
        try:
            name = plan_data.name
            age = plan_data.age
            weight = plan_data.weight
            height = plan_data.height
            fitness_goal = plan_data.fitness_goal
            activity_level = plan_data.activity_level
            gender = plan_data.gender
            user_id = plan_data.user_id
        except AttributeError as e:
            raise HTTPException(status_code=400, detail=f"Invalid input data: {str(e)}")

        # STEP 2: Calculate fitness metrics (BMI, TDEE, Calories, Protein)
        try:
            fitness_data = get_fitness_summary(
                weight=weight,
                height=height,
                age=age,
                gender=gender,
                activity_level=activity_level,
                goal=fitness_goal,
            )
            print(fitness_data)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Health calculation failed: {str(e)}")
        # STEP 3: Call ML Model API to generate personalized diet plan
        try:
            ml_payload = {
                "name": name,
                "gender": gender,
                "calories": fitness_data["AdjustedCalories"],
                "protein": fitness_data["ProteinIntake_g_per_day"],
            }

            response = requests.post(ML_MODEL_URL, json=ml_payload, timeout=10)

            if response.status_code != 200:
                raise HTTPException(
                    status_code=500,
                    detail=f"ML model server error: {response.status_code} - {response.text}",
                )

            diet_response = response.json()

            # Validate ML response structure
            required_keys = ["grams_per_day", "calories_per_day", "protein_per_day", "diet_category", "recommended_foods"]
            if not all(key in diet_response for key in required_keys):
                raise HTTPException(status_code=502, detail="Invalid response from ML model")
        except requests.exceptions.Timeout:
            raise HTTPException(status_code=504, detail="ML model server timeout")
        except requests.exceptions.ConnectionError:
            raise HTTPException(status_code=503, detail="Could not connect to ML model server")
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"ML model call failed: {str(e)}")
        # STEP 4: Save generated plan to MongoDb
        try:
            new_plan = {
                "user_id": user_id,
                "grams": diet_response.get("grams_per_day"),
                "calories": diet_response.get("calories_per_day"),
                "protein": diet_response.get("protein_per_day"),
                "category": diet_response.get("diet_category"),
                "food": diet_response.get("recommended_foods"),
            }

            result = diet_plan_collection.insert_one(new_plan)
            new_plan["id"] = str(result.inserted_id)
        except Exception as e:
            raise HTTPException(status_code=500, detail=f"Database insertion failed: {str(e)}")

       
        # STEP 5: Return success response

        return new_plan

    except HTTPException:
        # Re-raise handled FastAPI errors
        raise
    except Exception as e:
        # Log the full traceback for debugging (optional)
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Unexpected server error: {str(e)}")
