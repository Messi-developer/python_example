import os
from dotenv import load_dotenv

# dotEnv Setting
env_file = f"core/env/.env.{os.getenv('ENV', 'local')}"
load_dotenv(dotenv_path = env_file)

APP_PORT: int = os.getenv('APP_PORT')

ASYNC_DATABASE_TEMPLATE = 'mysql+aiomysql://{TOWN_NAME}:{TOWN_PASSWORD}@{TOWN_HOST}:{TOWN_PORT}/{DEFAULT_DATABASE}'
DATABASE_TEMPLATE = 'mysql+mysqlconnector://{TOWN_NAME}:{TOWN_PASSWORD}@{TOWN_HOST}:{TOWN_PORT}/{DEFAULT_DATABASE}'
DEFAULT_DATABASE = 'dbAPTi'

# 타운
TOWN_HOST: str = os.getenv('TOWN_HOST')
TOWN_NAME: str = os.getenv('TOWN_NAME')
TOWN_PASSWORD: str = os.getenv('TOWN_PASSWORD')
TOWN_PORT: str = os.getenv('TOWN_PORT')

TOWN_SECONDARY_HOST: str = os.getenv('TOWN_SECONDARY_HOST')
TOWN_SECONDARY_NAME: str = os.getenv('TOWN_SECONDARY_NAME')
TOWN_SECONDARY_PASSWORD: str = os.getenv('TOWN_SECONDARY_PASSWORD')
TOWN_SECONDARY_PORT: str = os.getenv('TOWN_SECONDARY_PORT')