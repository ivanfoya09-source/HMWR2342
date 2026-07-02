from fastapi import APIRouter
from models.schemas import CalculateRequest
from services.math_service import calculate

router = APIRouter(tags=["Calculator"])


@router.post("/calculate")
def calculator(request: CalculateRequest):
    return calculate(request)