from fastapi import FastAPI, HTTPException
from models import User
from typing import List
from uuid import uuid4, UUID
from schema import db

app = FastAPI()


@app.get("/api/users")
async def fetch_users():
    return db


@app.post("/api/users")
async def post_users(user: User):
    db.append(user)
    return {"user added" : user.id }


@app.delete("/api/users/{user_id}")
async def delete_user(user_id: UUID):
    for user in db:
        if user.id == user_id:
            db.remove(user)  
            return  
    raise HTTPException(
        status_code = 404,
        detail = f"User with user id {user_id} does not exist"
    )