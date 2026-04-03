from db.queries import create_user, get_users, update_user_role, update_user_status
from fastapi import HTTPException

def create_user_service(data,user):
    """
    This function help to create new user based on the role
    
    Args:
        data (dict): The data of the user to create
        user (dict): The current user
    """
    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Only admins have the right to create users.")
    
    return create_user(data)

def get_users_service(user):
    """
    This function help to get all the users
    
    Args:
        user (dict): The current user
    """
    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Only admins and analysts have the right to get users.")
    
    return get_users()

def update_role_service(user_id, role,user):
    """
    This function help to update the role of the user
    
    Args:
        user_id (int): The ID of the user to update
        role (str): The new role of the user
        user (dict): The current user

    """
    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Only admins have the right to update the role of the user.")
    
    return update_user_role(user_id, role)

def update_status_service(user_id, status,user):
    """
    This function help to update the status of the user
    
    Args:
        user_id (int): The ID of the user to update
        status (bool): The new status of the user
        user (dict): The current user
    """
    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Only admins have the right to update the status of the user.")
    
    return update_user_status(user_id, status)