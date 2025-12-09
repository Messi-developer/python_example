# api/routers.py

from fastapi import APIRouter
from api.endpoints import items, users, complex_reservation

routers = APIRouter()
routers.include_router(items.router, prefix='/items', tags=['items'])
routers.include_router(users.router, prefix='/users', tags=['users'])
routers.include_router(complex_reservation.router, prefix='/reservation', tags=['reservation'])