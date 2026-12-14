from datetime import datetime
from typing import Optional
import uuid

class UserDTO:
    def __init__(self, id: str = None, discord_id: str = None, username: str = None, 
                 email: str = None, nickname: str = None, is_dark_mode: bool = False,
                 created_at: datetime = None, updated_at: datetime = None, 
                 last_login: datetime = None, is_active: bool = True):
        self.id = id or str(uuid.uuid4())
        self.discord_id = discord_id
        self.username = username
        self.email = email
        self.nickname = nickname
        self.is_dark_mode = is_dark_mode
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()
        self.last_login = last_login
        self.is_active = is_active
    
    @classmethod
    def from_db(cls, db_user):
        """Create DTO from database model"""
        if not db_user:
            return None
        return cls(
            id=db_user.id,
            discord_id=db_user.discord_id,
            username=db_user.username,
            email=db_user.email,
            nickname=db_user.nickname,
            is_dark_mode=db_user.is_dark_mode,
            created_at=db_user.created_at,
            updated_at=db_user.updated_at,
            last_login=db_user.last_login,
            is_active=db_user.is_active
        )
    
    def to_db(self):
        """Convert DTO to database model"""
        from .datacontext import User
        return User(
            id=self.id,
            discord_id=self.discord_id,
            username=self.username,
            email=self.email,
            nickname=self.nickname,
            is_dark_mode=self.is_dark_mode,
            created_at=self.created_at,
            updated_at=self.updated_at,
            last_login=self.last_login,
            is_active=self.is_active
        )
    
    def to_dict(self):
        """Convert DTO to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'discord_id': self.discord_id,
            'username': self.username,
            'email': self.email,
            'nickname': self.nickname,
            'is_dark_mode': self.is_dark_mode,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'last_login': self.last_login.isoformat() if self.last_login else None,
            'is_active': self.is_active
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create DTO from dictionary"""
        if not data:
            return None
        return cls(
            id=data.get('id'),
            discord_id=data.get('discord_id'),
            username=data.get('username'),
            email=data.get('email'),
            nickname=data.get('nickname'),
            is_dark_mode=data.get('is_dark_mode', False),
            created_at=datetime.fromisoformat(data['created_at']) if data.get('created_at') else None,
            updated_at=datetime.fromisoformat(data['updated_at']) if data.get('updated_at') else None,
            last_login=datetime.fromisoformat(data['last_login']) if data.get('last_login') else None,
            is_active=data.get('is_active', True)
        )