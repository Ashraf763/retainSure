from app.models.user import User
from app.utils.database import Database
from app.utils.security import Security
from typing import List, Optional
import datetime

class UserService:
    def __init__(self):
        self.db = Database('users.db')
        self.security = Security()

    def get_all_users(self) -> List[User]:
        query = "SELECT * FROM users"
        users = self.db.execute_query(query)
        return [self._map_to_user(user) for user in users]

    def get_user_by_id(self, user_id: int) -> Optional[User]:
        query = "SELECT * FROM users WHERE id = ?"
        users = self.db.execute_query(query, (user_id,))
        return self._map_to_user(users[0]) if users else None

    def create_user(self, user_data: dict) -> User:
        password_hash = self.security.hash_password(user_data['password'])
        query = """
            INSERT INTO users (username, email, password_hash, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?)
        """
        now = datetime.datetime.utcnow()
        params = (
            user_data['username'],
            user_data['email'],
            password_hash,
            now,
            now
        )
        self.db.execute_query(query, params)
        return self.get_user_by_email(user_data['email'])

    def get_user_by_email(self, email: str) -> Optional[User]:
        query = "SELECT * FROM users WHERE email = ?"
        users = self.db.execute_query(query, (email,))
        return self._map_to_user(users[0]) if users else None

    @staticmethod
    def _map_to_user(row) -> User:
        return User(
            id=row['id'],
            username=row['username'],
            email=row['email'],
            password_hash=row['password_hash'],
            created_at=datetime.datetime.fromisoformat(row['created_at']),
            updated_at=datetime.datetime.fromisoformat(row['updated_at'])
        )