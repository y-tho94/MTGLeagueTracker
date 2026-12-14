from datetime import datetime
from typing import Optional
import uuid

class EventPlayerDTO:
    def __init__(self, id: str = None, event_id: str = None, user_id: str = None,
                 joined_at: datetime = None, status: str = None,
                 created_at: datetime = None, updated_at: datetime = None):
        self.id = id or str(uuid.uuid4())
        self.event_id = event_id
        self.user_id = user_id
        self.joined_at = joined_at
        self.status = status
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()
    
    @classmethod
    def from_db(cls, db_event_player):
        """Create DTO from database model"""
        if not db_event_player:
            return None
        return cls(
            id=db_event_player.id,
            event_id=db_event_player.event_id,
            user_id=db_event_player.user_id,
            joined_at=db_event_player.joined_at,
            status=db_event_player.status,
            created_at=db_event_player.created_at,
            updated_at=db_event_player.updated_at
        )
    
    def to_db(self):
        """Convert DTO to database model"""
        from .datacontext import EventPlayer
        return EventPlayer(
            id=self.id,
            event_id=self.event_id,
            user_id=self.user_id,
            joined_at=self.joined_at,
            status=self.status,
            created_at=self.created_at,
            updated_at=self.updated_at
        )
    
    def to_dict(self):
        """Convert DTO to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'event_id': self.event_id,
            'user_id': self.user_id,
            'joined_at': self.joined_at.isoformat() if self.joined_at else None,
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create DTO from dictionary"""
        if not data:
            return None
        return cls(
            id=data.get('id'),
            event_id=data.get('event_id'),
            user_id=data.get('user_id'),
            joined_at=datetime.fromisoformat(data['joined_at']) if data.get('joined_at') else None,
            status=data.get('status'),
            created_at=datetime.fromisoformat(data['created_at']) if data.get('created_at') else None,
            updated_at=datetime.fromisoformat(data['updated_at']) if data.get('updated_at') else None
        )