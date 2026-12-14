from datetime import datetime
from typing import Optional
import uuid

class PodPlayerDTO:
    def __init__(self, id: str = None, pod_id: str = None, user_id: str = None,
                 created_at: datetime = None, updated_at: datetime = None):
        self.id = id or str(uuid.uuid4())
        self.pod_id = pod_id
        self.user_id = user_id
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()
    
    @classmethod
    def from_db(cls, db_pod_player):
        """Create DTO from database model"""
        if not db_pod_player:
            return None
        return cls(
            id=db_pod_player.id,
            pod_id=db_pod_player.pod_id,
            user_id=db_pod_player.user_id,
            created_at=db_pod_player.created_at,
            updated_at=db_pod_player.updated_at
        )
    
    def to_db(self):
        """Convert DTO to database model"""
        from .datacontext import PodPlayer
        return PodPlayer(
            id=self.id,
            pod_id=self.pod_id,
            user_id=self.user_id,
            created_at=self.created_at,
            updated_at=self.updated_at
        )
    
    def to_dict(self):
        """Convert DTO to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'pod_id': self.pod_id,
            'user_id': self.user_id,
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
            pod_id=data.get('pod_id'),
            user_id=data.get('user_id'),
            created_at=datetime.fromisoformat(data['created_at']) if data.get('created_at') else None,
            updated_at=datetime.fromisoformat(data['updated_at']) if data.get('updated_at') else None
        )