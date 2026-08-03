import os

from dotenv import load_dotenv

load_dotenv()

COUNTRIES = ['Canada', 'Greece', 'Japan', 'Egypt', 'Brazil']

def config_for_db():
    return {"user": os.getenv('DB_USER'),
            "password": os.getenv('DB_PASSWORD'),
            "host": os.getenv('DB_HOST'),
            "port": os.getenv('DB_PORT')
            }

