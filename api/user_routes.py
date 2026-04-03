from fastapi import APIRouter, Depends
from core.dependencies import role_required
from models.user import UserCreate, UserRoleUpdate, UserStatusUpdate
from services.user_service import create_user_service, get_users_service, update_role_service, update_status_service


router = APIRouter()

@router.post("/")
def create_user(user: UserCreate, current_user=Depends(role_required(["admin"]))):
    """
    This function help to create new user based on the role
    
    Args:
        user (UserCreate): The data of the user to create Pydantic Structure
        current_user (dict): The current user
    """
    return create_user_service(user.model_dump(),current_user)


@router.get("/")
def get_users(current_user=Depends(role_required(["admin"]))):
    """
    This function help to get all the users
    
    Args:
        current_user (dict): The current user

    """
    return get_users_service(current_user)


@router.put("/{user_id}/role")
def update_role(
    user_id: int,
    data: UserRoleUpdate,
    current_user=Depends(role_required(["admin"]))
):
   """
   This function help to update the role of the user
   
   Args:
       user_id (int): The ID of the user to update
       data (UserRoleUpdate): The data of the user to update Pydantic Structure
       current_user (dict): The current user
   """
   return update_role_service(user_id, data.role, current_user)

@router.put("/{user_id}/status")
def update_status(
    user_id: int,
    data: UserStatusUpdate,
    current_user=Depends(role_required(["admin"]))
):  
    """
    This function help to update the status of the user
    
    Args:
        user_id (int): The ID of the user to update
        data (UserStatusUpdate): The data of the user to update Pydanctic Structure
        current_user (dict): The current user
    """
    return update_status_service(user_id, data.status, current_user)