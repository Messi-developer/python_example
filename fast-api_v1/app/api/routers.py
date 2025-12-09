from fastapi import APIRouter
from app.api.endpoints import user

routers = APIRouter()
routers.include_router(user.router, prefix='/users', tags=['users'])