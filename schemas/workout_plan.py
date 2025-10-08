def workout_plan_create_entity(item) -> dict:
    return {
        "user_id": item.user_id,
        "plan_name": item.plan_name,
        "goal": item.goal,
        "duration_weeks": item.duration_weeks,
        "sessions_per_week": item.sessions_per_week,
        "intensity_level": item.intensity_level,
        "total_duration_minutes": item.total_duration_minutes,
        "equipment_needed": item.equipment_needed,
        "notes": item.notes
    }

def workout_plan_out_entity(item) -> dict:
    return {
        "id": str(item.id) if getattr(item, "id", None) else None,
        "user_id": item.user_id,
        "plan_name": item.plan_name,
        "goal": item.goal,
        "duration_weeks": item.duration_weeks,
        "sessions_per_week": item.sessions_per_week,
        "intensity_level": item.intensity_level,
        "total_duration_minutes": item.total_duration_minutes,
        "equipment_needed": item.equipment_needed,
        "notes": item.notes
    }
