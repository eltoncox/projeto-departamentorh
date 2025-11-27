import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    MYSQL_HOST = os.getenv('MYSQL_HOST', 'localhost')
    MYSQL_USER = os.getenv('MYSQL_USER', 'elton')
    MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD', 'mysql3307')
    MYSQL_DATABASE = os.getenv('MYSQL_DATABASE', 'empresa_db')
    MYSQL_PORT = int(os.getenv('MYSQL_PORT', 3307))