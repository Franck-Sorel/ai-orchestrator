from pydantic import BaseModel, Field


class ExecuteRequest(BaseModel):
    prompt: str = Field(min_length=1, description="The user task to execute")


class ExecuteResponse(BaseModel):
    task_type: str
    provider: str
    response: str
