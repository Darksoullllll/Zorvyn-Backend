from db.queries import create_record, get_records, update_record,delete_record
from fastapi import HTTPException

def create_record_service(data, user):
    """
    This function help to create new record based on the role only admin are allowed
    
    Args:
        data (dict): The data of the record to create
        user (dict): The current user
    """

    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Only admins have the right to create records.")
    return create_record(data)

def get_records_service(filters=None,user = "admin"):
    """
    This function help to get all the records based on the role only admin and analyst are allowed
    
    Args:
        filters (dict): The filters to apply to the records
        user (dict): The current user
    """

    if user["role"] not in ["admin", "analyst"]:
        raise HTTPException(status_code=403, detail="Only admins and analysts have the right to get records.")
    return get_records(filters)


def update_record_service(record_id, data, user):
    """
    This function help to update the record based on the role only admin are allowed
    
    Args:
        record_id (int): The ID of the record to update
        data (dict): The data of the record to update
        user (dict): The current user
    """
    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Only admins have the right to update records.")
    data.pop("id", None)
    return update_record(record_id, data)

def delete_record_service(record_id, user):
    """
    This function help to delete the record based on the role only admin are allowed
    
    Args:
        record_id (int): The ID of the record to delete
        user (dict): The current user
    """

    if user["role"] != "admin":
        raise HTTPException(status_code=403, detail="Only admins have the right to delete records.")
    return delete_record(record_id)