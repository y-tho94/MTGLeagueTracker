from datetime import datetime
from typing import Optional
import uuid

class LeaguePlayerDTO:
    def __init__(self, id: str = None, league_id: str = None, user_id: str = None,
                 joined_at: datetime = None, status: str = None, wins: int = 0,
                 draws: int = 0, losses: int = 0, is_host: bool = False,
                 created_at: datetime = None, updated_at: datetime = None):
        self.id = id or str(uuid.uuid4())
        self.league_id = league_id
        self.user_id = user_id
        self.joined_at = joined_at
        self.status = status
        self.wins = wins
        self.draws = draws
        self.losses = losses
        self.is_host = is_host
        self.created_at = created_at or datetime.utcnow()
        self.updated_at = updated_at or datetime.utcnow()
    
    @classmethod
    def from_db(cls, db_league_player):
        """Create DTO from database model"""
        if not db_league_player:
            return None
        return cls(
            id=db_league_player.id,
            league_id=db_league_player.league_id,
            user_id=db_league_player.user_id,
            joined_at=db_league_player.joined_at,
            status=db_league_player.status,
            wins=db_league_player.wins,
            draws=db_league_player.draws,
            losses=db_league_player.losses,
            is_host=db_league_player.is_host,
            created_at=db_league_player.created_at,
            updated_at=db_league_player.updated_at
        )
    
    def to_db(self):
        """Convert DTO to database model"""
        from .datacontext import LeaguePlayer
        return LeaguePlayer(
            id=self.id,
            league_id=self.league_id,
            user_id=self.user_id,
            joined_at=self.joined_at,
            status=self.status,
            wins=self.wins,
            draws=self.draws,
            losses=self.losses,
            is_host=self.is_host,
            created_at=self.created_at,
            updated_at=self.updated_at
        )
    
    def to_dict(self):
        """Convert DTO to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'league_id': self.league_id,
            'user_id': self.user_id,
            'joined_at': self.joined_at.isoformat() if self.joined_at else None,
            'status': self.status,
            'wins': self.wins,
            'draws': self.draws,
            'losses': self.losses,
            'is_host': self.is_host,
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
            league_id=data.get('league_id'),
            user_id=data.get('user_id'),
            joined_at=datetime.fromisoformat(data['joined_at']) if data.get('joined_at') else None,
            status=data.get('status'),
            wins=data.get('wins', 0),
            draws=data.get('draws', 0),
            losses=data.get('losses', 0),
            is_host=data.get('is_host', False),
            created_at=datetime.fromisoformat(data['created_at']) if data.get('created_at') else None,
            updated_at=datetime.fromisoformat(data['updated_at']) if data.get('updated_at') else None
        )