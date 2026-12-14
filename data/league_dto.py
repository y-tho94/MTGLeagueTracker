from datetime import datetime
from typing import Optional
import uuid

class LeagueDTO:
    def __init__(self, id: str = None, name: str = None, description: str = None,
                 start_date: datetime = None, end_date: datetime = None,
                 created_at: datetime = None, updated_at: datetime = None,
                 creator_id: str = None, status: str = None):
        self.id = id or str(uuid.uuid4())
        self.name = name
        self.description = description
        self.start_date = start_date
        self.end_date = end_date
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()
        self.creator_id = creator_id
        self.status = status
    
    @classmethod
    def from_db(cls, db_league):
        """Create DTO from database model"""
        if not db_league:
            return None
        return cls(
            id=db_league.id,
            name=db_league.name,
            description=db_league.description,
            start_date=db_league.start_date,
            end_date=db_league.end_date,
            created_at=db_league.created_at,
            updated_at=db_league.updated_at,
            creator_id=db_league.creator_id,
            status=db_league.status
        )
    
    def to_db(self):
        """Convert DTO to database model"""
        from .datacontext import League
        return League(
            id=self.id,
            name=self.name,
            description=self.description,
            start_date=self.start_date,
            end_date=self.end_date,
            created_at=self.created_at,
            updated_at=self.updated_at,
            creator_id=self.creator_id,
            status=self.status
        )
    
    def to_dict(self):
        """Convert DTO to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'creator_id': self.creator_id,
            'status': self.status
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create DTO from dictionary"""
        if not data:
            return None
        return cls(
            id=data.get('id'),
            name=data.get('name'),
            description=data.get('description'),
            start_date=datetime.fromisoformat(data['start_date']) if data.get('start_date') else None,
            end_date=datetime.fromisoformat(data['end_date']) if data.get('end_date') else None,
            created_at=datetime.fromisoformat(data['created_at']) if data.get('created_at') else None,
            updated_at=datetime.fromisoformat(data['updated_at']) if data.get('updated_at') else None,
            creator_id=data.get('creator_id'),
            status=data.get('status')
        )