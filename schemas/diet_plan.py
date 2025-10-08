def diet_plan_create_entity(item) -> dict:
    return {
        "user_id": item.user_id,
        "plan_name": item.plan_name,
        "total_calories": item.total_calories,
        "protein": item.protein,
        "carbs": item.carbs,
        "fats": item.fats,
        "meals_per_day": item.meals_per_day,
        "duration_days": item.duration_days,
        "notes": item.notes
    }

def diet_plan_out_entity(item) -> dict:
    return {
        "id": str(item.id) if getattr(item, "id", None) else None,
        "user_id": item.user_id,
        "plan_name": item.plan_name,
        "total_calories": item.total_calories,
        "protein": item.protein,
        "carbs": item.carbs,
        "fats": item.fats,
        "meals_per_day": item.meals_per_day,
        "duration_days": item.duration_days,
        "notes": item.notes
    }
