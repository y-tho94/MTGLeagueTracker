from datetime import datetime
from typing import Optional
import uuid

class PodDTO:
    def __init__(self, id: str = None, event_id: str = None, league_id: str = None,
                 name: str = None, created_at: datetime = None, updated_at: datetime = None,
                 winner_id: str = None, is_draw: bool = None):
        self.id = id or str(uuid.uuid4())
        self.event_id = event_id
        self.league_id = league_id
        self.name = name
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()
        self.winner_id = winner_id
        self.is_draw = is_draw
    
    @classmethod
    def from_db(cls, db_pod):
        """Create DTO from database model"""
        if not db_pod:
            return None
        return cls(
            id=db_pod.id,
            event_id=db_pod.event_id,
            league_id=db_pod.league_id,
            name=db_pod.name,
            created_at=db_pod.created_at,
            updated_at=db_pod.updated_at,
            winner_id=db_pod.winner_id,
            is_draw=db_pod.is_draw
        )
    
    def to_db(self):
        """Convert DTO to database model"""
        from .datacontext import Pod
        return Pod(
            id=self.id,
            event_id=self.event_id,
            league_id=self.league_id,
            name=self.name,
            created_at=self.created_at,
            updated_at=self.updated_at,
            winner_id=self.winner_id,
            is_draw=self.is_draw
        )
    
    def to_dict(self):
        """Convert DTO to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'event_id': self.event_id,
            'league_id': self.league_id,
            'name': self.name,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'winner_id': self.winner_id,
            'is_draw': self.is_draw
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create DTO from dictionary"""
        if not data:
            return None
        return cls(
            id=data.get('id'),
            event_id=data.get('event_id'),
            league_id=data.get('league_id'),
            name=data.get('name'),
            created_at=datetime.fromisoformat(data['created_at']) if data.get('created_at') else None,
            updated_at=datetime.fromisoformat(data['updated_at']) if data.get('updated_at') else None,
            winner_id=data.get('winner_id'),
            is_draw=data.get('is_draw')
        )