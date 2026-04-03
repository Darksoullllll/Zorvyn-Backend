from fastapi import APIRouter, Depends, Query
from core.dependencies import role_required
from models.record import RecordCreate, RecordUpdate
from services.record_service import create_record_service, get_records_service, update_record_service, delete_record_service

router = APIRouter()


@router.post("/")
def create_record(record: RecordCreate, user=Depends(role_required(["admin"]))):
    """
    This function help to create new record based on the role only admin are allowed
    
    Args:
        record (RecordCreate): The data of the record to create Pydantic Structure
        user (dict): The current user
    """
    return create_record_service(record.model_dump(), user)


@router.get("/")
def get_records(type: str = Query(None),category: str = Query(None),user=Depends(role_required(["admin", "analyst"]))):
    """
    This function help to get all the records based on the role only admin and analyst are allowed
    
    Args:
        type (str): The type of the record to get
        category (str): The category of the record to get
        user (dict): The current user
    """
    filters = {"type": type, "category": category}
    return get_records_service(filters,user)


@router.put("/{record_id}")
def update_record(record_id: int, record: RecordUpdate, user=Depends(role_required(["admin"]))):
    """
    This function help to update the record based on the role only admin are allowed
    
    Args:
        record_id (int): The ID of the record to update
        record (RecordUpdate): The data of the record to update Pydantic Structure
        user (dict): The current user
    """
    return update_record_service(record_id, record.model_dump(exclude_unset=True), user)

@router.delete("/{record_id}")
def delete_record(record_id: int, user=Depends(role_required(["admin"]))):
    """
    This function help to delete the record based on the role only admin are allowed
    
    Args:
        record_id (int): The ID of the record to delete
        user (dict): The current user
    """
    return delete_record_service(record_id, user)