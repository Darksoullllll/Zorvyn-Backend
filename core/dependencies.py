from fastapi import Depends,HTTPException,Header


VALID_ROLES = ["admin","analyst","viewer"]

def get_current_user(x_role: str = Header(...),):
    if x_role not in VALID_ROLES:
        raise HTTPException(400, "Invalid role")

    return {"id": 1, "role": x_role, "status": "active"}


def role_required(allowed_roles: list):
    def wrapper(user=Depends(get_current_user)):
        if user["status"] != "active":
            raise HTTPException(403, "Inactive user")

        if user["role"] not in allowed_roles:
            raise HTTPException(403, "Forbidden")

        return user

    return wrapper