from pydantic import BaseModel
from typing import List, Optional
from uuid import UUID, uuid4
from enum import Enum
from .role import Role

class User(BaseModel):
    id: Optional[UUID] = uuid4
    first_name: str
    last_name: str
    roles: List[Role]