from datetime import datetime
from typing import Optional
import uuid

class EventDTO:
    def __init__(self, id: str = None, league_id: str = None, name: str = None,
                 description: str = None, start_date: datetime = None, end_date: datetime = None,
                 event_code: str = None, event_password: str = None, qr_code: str = None,
                 created_at: datetime = None, updated_at: datetime = None,
                 status: str = None, host_id: str = None):
        self.id = id or str(uuid.uuid4())
        self.league_id = league_id
        self.name = name
        self.description = description
        self.start_date = start_date
        self.end_date = end_date
        self.event_code = event_code
        self.event_password = event_password
        self.qr_code = qr_code
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()
        self.status = status
        self.host_id = host_id
    
    @classmethod
    def from_db(cls, db_event):
        """Create DTO from database model"""
        if not db_event:
            return None
        return cls(
            id=db_event.id,
            league_id=db_event.league_id,
            name=db_event.name,
            description=db_event.description,
            start_date=db_event.start_date,
            end_date=db_event.end_date,
            event_code=db_event.event_code,
            event_password=db_event.event_password,
            qr_code=db_event.qr_code,
            created_at=db_event.created_at,
            updated_at=db_event.updated_at,
            status=db_event.status,
            host_id=db_event.host_id
        )
    
    def to_db(self):
        """Convert DTO to database model"""
        from .datacontext import Event
        return Event(
            id=self.id,
            league_id=self.league_id,
            name=self.name,
            description=self.description,
            start_date=self.start_date,
            end_date=self.end_date,
            event_code=self.event_code,
            event_password=self.event_password,
            qr_code=self.qr_code,
            created_at=self.created_at,
            updated_at=self.updated_at,
            status=self.status,
            host_id=self.host_id
        )
    
    def to_dict(self):
        """Convert DTO to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'league_id': self.league_id,
            'name': self.name,
            'description': self.description,
            'start_date': self.start_date.isoformat() if self.start_date else None,
            'end_date': self.end_date.isoformat() if self.end_date else None,
            'event_code': self.event_code,
            'event_password': self.event_password,
            'qr_code': self.qr_code,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'status': self.status,
            'host_id': self.host_id
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create DTO from dictionary"""
        if not data:
            return None
        return cls(
            id=data.get('id'),
            league_id=data.get('league_id'),
            name=data.get('name'),
            description=data.get('description'),
            start_date=datetime.fromisoformat(data['start_date']) if data.get('start_date') else None,
            end_date=datetime.fromisoformat(data['end_date']) if data.get('end_date') else None,
            event_code=data.get('event_code'),
            event_password=data.get('event_password'),
            qr_code=data.get('qr_code'),
            created_at=datetime.fromisoformat(data['created_at']) if data.get('created_at') else None,
            updated_at=datetime.fromisoformat(data['updated_at']) if data.get('updated_at') else None,
            status=data.get('status'),
            host_id=data.get('host_id')
        )