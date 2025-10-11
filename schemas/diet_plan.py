def diet_plan_create_entity(item) -> dict:
    return {
        "user_id": item.user_id,
        "grams": item.grams,
        "calories": item.calories,
        "protein": item.protein,
        "category": item.category,
        "food_items": item.food_items
    }

def diet_plan_out_entity(item) -> dict:
    return {
        "id": str(item.id) if getattr(item, "id", None) else None,
        "user_id": item.user_id,
        "grams": item.grams,
        "calories": item.calories,
        "protein": item.protein,
        "category": item.category,
        "food_items": item.food_items
    }
