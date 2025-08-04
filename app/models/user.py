from dataclasses import dataclass
from datetime import datetime

@dataclass
class User:
    id: int = None
    username: str = None
    email: str = None
    password_hash: str = None
    created_at: datetime = None
    updated_at: datetime = None

    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }