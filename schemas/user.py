# Create entity to insert into DB
def user_create_entity(item) -> dict:
    return {
        "username": item.username,
        "email": item.email,
        "password": item.password
    }

# Entity for login (used internally)
def user_login_entity(item) -> dict:
    return {
        "email": item.email,
        "password": item.password
    }

# Output entity (for responses)
def user_out_entity(item) -> dict:
    return {
        "id": str(item["_id"]) if "_id" in item else getattr(item, "id", None),
        "username": item["username"] if "username" in item else getattr(item, "username", None),
        "email": item["email"] if "email" in item else getattr(item, "email", None),
        # Note: password is intentionally omitted
    }
