# ...existing code...

def user_create_entity(item) -> dict:
    return {
        "email": item.email,
        "password": item.password,
        "age": item.age,
        "gender": item.gender,
        "height": item.height,
        "weight": item.weight,
        "activity_level": item.activity_level,
        "goal": item.goal,
        "food_preference": item.food_preference,
        "budget": item.budget
    }

def user_login_entity(item) -> dict:
    return {
        "email": item.email,
        "password": item.password
    }

def user_out_entity(item) -> dict:
    return {
        "id": str(item.id) if item.id else None,
        "email": item.email,
        "age": item.age,
        "gender": item.gender,
        "height": item.height,
        "weight": item.weight,
        "activity_level": item.activity_level,
        "goal": item.goal,
        "food_preference": item.food_preference,
        "budget": item.budget
    }
# ...existing code...