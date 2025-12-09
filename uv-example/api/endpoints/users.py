# contollers.endpoints.users.py

from fastapi import APIRouter

router = APIRouter()

@router.get('/{userId}')
async def getUsers(userId: str):
    return {'userId': userId}