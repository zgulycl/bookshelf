from dataclasses import asdict


from psycopg.rows import class_row
from psycopg.errors import UniqueViolation
from services.auth import EmailTakenError

from db import get_connection
from dto.user import UserUpdate
from models.user import User 


class UserNotFoundError(Exception):
    pass


class UserService: 
    
    def find_user(self, conn, user_id: int) -> User:
        with conn.cursor(row_factory=class_row(User)) as cur:
            user = cur.execute(
                        "SELECT * FROM users WHERE id = %s ",
                        (user_id,),
                    ).fetchone()
            if user is None:
                    raise UserNotFoundError()
            return user

    def get_user(self, user_id: int) -> User:
        with get_connection() as conn:
            return self.find_user(conn, user_id)
        
    def update_user(self, user: UserUpdate, user_id: int): 
        try:
            with get_connection() as conn:
                with conn.cursor(row_factory=class_row(User)) as cur:
                    saved_user = self.find_user(conn, user_id)
                    changes = user.model_dump(exclude_unset= True)
                    if changes.get("email"):
                        changes["email"] = changes["email"].lower()
                        updated_user = cur.execute(
                            """
                            UPDATE users
                            SET name = %(name)s, email = %(email)s
                            WHERE id = %(id)s
                            RETURNING *
                            """,
                            {**asdict(saved_user), **changes}
                        ).fetchone()
                        assert updated_user is not None
                        return updated_user
        except UniqueViolation:
                raise EmailTakenError()

    def delete_user(self, user_id: int) -> None:
        with get_connection() as conn:
            self.find_user(conn, user_id)
            conn.execute("DELETE FROM users WHERE id = %s", (user_id,))