from pydantic import BaseModel,EmailStr
from typing import Literal


# Pydantic Structure fot the User Creation
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role: Literal["admin", "analyst", "viewer"]
    status: bool = True

# Pydantic Structure for the User Role Update
class UserRoleUpdate(BaseModel):
    role: Literal["admin", "analyst", "viewer"]

# Pydantic Structure for the User Status Update
class UserStatusUpdate(BaseModel):
    status: bool = True
