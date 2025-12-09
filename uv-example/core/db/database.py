from sqlalchemy import create_engine, Column, Integer, DateTime
# 비동기
# from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import declarative_base, sessionmaker
from core import config

# 비동기 DB (병렬처리)
# ASYNC_DATABASE_URL = config.ASYNC_DATABASE_TEMPLATE.format(
#     TOWN_NAME = config.TOWN_NAME,
#     TOWN_PASSWORD = config.TOWN_PASSWORD,
#     TOWN_HOST = config.TOWN_HOST,
#     TOWN_PORT = config.TOWN_PORT,
#     DEFAULT_DATABASE = config.DEFAULT_DATABASE
# )

# engine = create_async_engine(ASYNC_DATABASE_URL, echo = True)  # echo 쿼리 로그 출력용
# AsyncSessionLocal = sessionmaker(
#     bind = engine,
#     class_= AsyncSession,
#     expire_on_commit = False,
#     autoflush = False,
#     autocommit = False,
# )

# 동기 DB
DATABASE_URL = config.DATABASE_TEMPLATE.format(
    TOWN_NAME = config.TOWN_NAME,
    TOWN_PASSWORD = config.TOWN_PASSWORD,
    TOWN_HOST = config.TOWN_HOST,
    TOWN_PORT = config.TOWN_PORT,
    DEFAULT_DATABASE = config.DEFAULT_DATABASE
)

engine = create_engine(DATABASE_URL, echo = True)  # echo 쿼리 로그 출력용
SessionLocal = sessionmaker(bind = engine, autoflush = False, autocommit = False)

Base = declarative_base()