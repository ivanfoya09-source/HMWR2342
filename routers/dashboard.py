from fastapi import APIRouter
from services.api_services import get_user_dashboard

router = APIRouter(tags=["Dashboard"])

@router.get("/user-dashboard/{user_id}")
def user_dashboard(user_id: int):
    return get_user_dashboard(user_id)