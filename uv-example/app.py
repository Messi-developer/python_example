# app.py

from fastapi import FastAPI
from api.routers import routers

app = FastAPI()

app.include_router(routers, prefix='/api')

@app.get('/')
async def readRoot():
    return {'Hello Word'}