from typing import Union
from fastapi import APIRouter

router = APIRouter()

@router.get('/{itemId}')
async def readItems(itemId: int, q: Union[str, None] = None):
    return {'itemId': itemId, 'q': q}