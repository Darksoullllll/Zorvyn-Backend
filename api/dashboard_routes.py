from fastapi import APIRouter, Depends, Query
from core.dependencies import role_required
from services.dashboard_service import summary_service

router = APIRouter()


@router.get("/summary")
def summary(
    start_date: str = Query(None),
    end_date: str = Query(None),
    type: str = Query(None),
    category: str = Query(None),
    user=Depends(role_required(["admin", "analyst", "viewer"]))
):
    filters = {
        "start_date": start_date,
        "end_date": end_date,
        "type": type,
        "category": category
    }
    return summary_service(filters)