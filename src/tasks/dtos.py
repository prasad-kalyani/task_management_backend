from pydantic import BaseModel

class TaskCreateDto(BaseModel):
    title: str
    description: str
    is_completed: bool = False

class TaskResponseDto(BaseModel):
    id: int
    title: str
    user_id : int | None