from typing import Dict, Any
from pydantic import BaseModel

class CalculateRequest(BaseModel):
    operation: str
    params: Dict[str, Any]