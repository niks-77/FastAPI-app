from models import User, Role
from typing import List
from uuid import uuid4

db: List[User] = [
    User(
        id = uuid4(),
        first_name = "Pam",
        last_name = "Bizzli",
        roles = [Role.admin]
    ),
    User(
        id = uuid4(),
        first_name = "Jim",
        last_name = "Bi",
        roles = [Role.user]
    )
]
