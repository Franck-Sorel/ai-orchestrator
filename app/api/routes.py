from fastapi import APIRouter

from app.core.router import route_prompt
from app.models.task import ExecuteRequest, ExecuteResponse


router = APIRouter()


@router.post("/execute", response_model=ExecuteResponse)
def execute_task(payload: ExecuteRequest) -> ExecuteResponse:
    return route_prompt(payload.prompt)
