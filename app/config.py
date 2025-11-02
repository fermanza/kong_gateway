import os
from dotenv import load_dotenv

load_dotenv()

SECRET_KEY = os.getenv("SECRET_KEY", "default-secret-key")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

FAKE_USERS_DB = {
    "fernando": {
        "username": "fernando",
        "hashed_password": os.getenv("FERNANDO_HASHED_PASSWORD", "")
    }
}