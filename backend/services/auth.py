import os
from datetime import datetime, timedelta, timezone

import jwt
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError
from psycopg.errors import UniqueViolation
from psycopg.rows import class_row

from db import get_connection
from dto.user import Login, Signup
from models.user import User

SECRET_KEY = os.environ["SECRET_KEY"]
ph = PasswordHasher() 

class EmailTakenError(Exception):
    pass

class InvalidLoginError(Exception):
    pass
    
class AuthService: 
    def signup(self, data: Signup) -> User: 
        try: 
            with get_connection() as conn:
                with conn.cursor(row_factory= class_row(User)) as cur: 
                    user = cur.execute(
                            """
                            INSERT INTO users (name, email, hashed_password)
                            VALUES (%s, %s, %s)
                            RETURNING id, name, email, hashed_password
                            """,
                            (data.name, data.email.lower(), ph.hash(data.password)),
                        ).fetchone()
                    assert user is not None
                    return user             
        except UniqueViolation:
            raise EmailTakenError

    def login(self, data: Login) -> str:
            with get_connection() as conn:
                with conn.cursor(row_factory=class_row(User)) as cur:
                    user = cur.execute(
                        """
                        SELECT id, name, email, hashed_password
                        FROM users WHERE email = %s
                        """,
                        (data.email.lower(),),
                    ).fetchone()
    
            if user is None:
                raise InvalidLoginError()
            try:
                ph.verify(user.hashed_password, data.password)
            except VerifyMismatchError:
                raise InvalidLoginError()
    
            return self.create_token(user.id)

    def create_token(self, user_id:int) -> str:
        payload = {
            "sub" : str(user_id),
            "exp" : datetime.now(timezone.utc) + timedelta(hours=1),
        }
        return jwt.encode(payload, SECRET_KEY, algorithm="HS256")
        
        
        