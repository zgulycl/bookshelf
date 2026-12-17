import os
import jwt 

from dotenv import load_dotenv
from datetime import datetime, timedelta, timezone 

load_dotenv()

SECRET_KEY = os.environ["SECRET_KEY"]

def create_token(profile_id: int):
    expires = datetime.now(timezone.utc) + timedelta(days = 1)
    dict_token = {"sub": str(profile_id), "exp": expires}
    token = jwt.encode(dict_token, SECRET_KEY, algorithm="HS256")
    return token 