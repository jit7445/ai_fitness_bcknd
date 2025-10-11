def gen_plan_create_entity(item) -> dict:
    return {
        "user_id": item.user_id,
        "plan_type": item.plan_type,
        "description": item.description,
        "created_at": item.created_at
    }
 