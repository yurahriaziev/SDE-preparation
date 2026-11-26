from pydantic import BaseModel, field_validator

class TodoBase(BaseModel):
    id: int
    title: str
    completed: bool = False

    @field_validator('title')
    @classmethod
    def title_not_empty(cls, value):
        if not value.strip():
            raise ValueError("Title must not be empty!")
        return value

class TodoCreate(TodoBase):
    pass

class TodoRead(TodoBase):
    id: int

    class Config:
        orm_mode = True