from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from app.schemas.user import UserRead
from app.crud.user import getUsers
from app.api.deps import getDB

router = APIRouter()

@router.get('/', response_model=List[UserRead])
async def getUsers(offset: int = 0, limit: int = 10, db: Session = Depends(getDB)):
    users = getUsers(db, offset, limit)
    return users
