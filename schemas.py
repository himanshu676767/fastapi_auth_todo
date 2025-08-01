
from typing import List, Optional
from pydantic import BaseModel, EmailStr
# User Schemas
from pydantic import BaseModel

from pydantic import BaseModel

class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str

class TodoCreate(BaseModel):
    title: str
    description: str

class TodoUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    status: bool | None = None

from pydantic import BaseModel

class TodoResponse(BaseModel):
    id: int
    title: str
    description: str
    status: str   # <--- FIXED (was bool before)
    owner_id: int

    class Config:
        orm_mode = True

    class Config:
        orm_mode = True
