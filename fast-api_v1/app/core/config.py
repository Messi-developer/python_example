import os
from dotenv import load_dotenv

load_dotenv()
DB_HOST = os.getenv('TOWN_HOST', 'localhost')
DB_PORT = os.getenv('TOWN_PORT', 33306)
DB_USER = os.getenv('TOWN_NAME', 'root')
DB_PASSWORD = os.getenv('TOWN_PASSWORD', 'root')



