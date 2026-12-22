import os
import jwt 

from dotenv import load_dotenv
from datetime import datetime, timedelta, timezone 
from fastapi import Depends, HTTPException 
from fastapi.security import HTTPBearer
from sqlalchemy import select
from sqlalchemy.orm.session import Session
from database import engine 
from models import User


load_dotenv()

SECRET_KEY = os.environ["SECRET_KEY"]
bearer = HTTPBearer()

def create_token(user_id: int):
    expires = datetime.now(timezone.utc) + timedelta(days = 1)
    dict_token = {"sub": str(user_id), "exp": expires}
    token = jwt.encode(dict_token, SECRET_KEY, algorithm="HS256")
    return token 

def get_current_user(credentials = Depends(bearer)):
    try: 
        decode_token = jwt.decode(credentials.credentials, SECRET_KEY, algorithms = ["HS256"])
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail = "Please log in again")
    profile_id = int(decode_token["sub"])
    with Session(engine) as session: 
        user = session.scalars(select(User).where(User.id == profile_id)).first()
        if user is None: 
            raise HTTPException(status_code=401, detail = "Profile not found")
        else:
            return user
            
                
            
        
        
    
        
    