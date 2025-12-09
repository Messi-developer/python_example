from fastapi import FastAPI
from app.api.routers import routers

app = FastAPI(
    title = 'First FastAPI',
    description = 'This is a simple API for a first FastAPI project',
    version = '0.1.0',
    openapi_url='/openapi.json', # OpenAPI 스펙 문서 경로
    docs_url='/docs', # Swagger UI 경로
    redoc_url='redoc' # ReDoc 경로
)

app.include_router(routers, prefix='/api')