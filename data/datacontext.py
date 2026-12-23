import asyncio
from sqlalchemy import Column, Integer, String, JSON, ForeignKey, Boolean, DateTime
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import relationship, declarative_base
import os
import uuid

Base = declarative_base()

class Context:
    def __init__(self):
        self.engine = None
        self.async_session_factory = None

    def set_engine(self):
        conn_str = os.getenv("CONNECTION_STRING")
        self.engine = create_async_engine(conn_str, pool_pre_ping=True)
        self.async_session_factory = async_sessionmaker(self.engine, class_=AsyncSession, expire_on_commit=False)
    
    async def create_tables(self):
        async with self.engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
        print("Tables created")

class User(Base):
    __tablename__ = 'users'
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    discord_id = Column(String(100), unique=True, nullable=False)
    username = Column(String(100), nullable=False)
    email = Column(String(255), unique=True)
    nickname = Column(String(100))
    is_dark_mode = Column(Boolean, default=False)
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)
    last_login = Column(DateTime)
    is_active = Column(Boolean, default=True)

class League(Base):
    __tablename__ = 'leagues'
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String(255), nullable=False)
    description = Column(String(1000))
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)
    creator_id = Column(String(36), ForeignKey('users.id'), nullable=False)
    status = Column(String(50), nullable=False)  # Scheduled, Active, Completed, Cancelled
    deleted_at = Column(DateTime, nullable=True)
    creator = relationship("User")

class LeaguePlayer(Base):
    __tablename__ = 'league_players'
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    league_id = Column(String(36), ForeignKey('leagues.id'), nullable=False)
    user_id = Column(String(36), ForeignKey('users.id'), nullable=False)
    joined_at = Column(DateTime, nullable=False)
    status = Column(String(50), nullable=False)  # Registered, Dropped, Suspended
    wins = Column(Integer, default=0)
    draws = Column(Integer, default=0)
    losses = Column(Integer, default=0)
    is_host = Column(Boolean, default=False)
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)
    league = relationship("League")
    user = relationship("User")

class Event(Base):
    __tablename__ = 'events'
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    league_id = Column(String(36), ForeignKey('leagues.id'), nullable=False)
    name = Column(String(255), nullable=False)
    description = Column(String(1000))
    start_date = Column(DateTime, nullable=False)
    end_date = Column(DateTime, nullable=False)
    event_code = Column(String(100), unique=True, nullable=False)
    event_password = Column(String(255), nullable=False)
    qr_code = Column(String(500))
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)
    status = Column(String(50), nullable=False)  # Scheduled, Active, Completed, Cancelled
    host_id = Column(String(36), ForeignKey('users.id'), nullable=False)
    league = relationship("League")
    host = relationship("User")

class EventPlayer(Base):
    __tablename__ = 'event_players'
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    event_id = Column(String(36), ForeignKey('events.id'), nullable=False)
    user_id = Column(String(36), ForeignKey('users.id'), nullable=False)
    joined_at = Column(DateTime, nullable=False)
    status = Column(String(50), nullable=False)  # Registered, Dropped, Attended, Missed
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)
    event = relationship("Event")
    user = relationship("User")

class Pod(Base):
    __tablename__ = 'pods'
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    event_id = Column(String(36), ForeignKey('events.id'), nullable=False)
    league_id = Column(String(36), ForeignKey('leagues.id'), nullable=False)
    name = Column(String(255))
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)
    winner_id = Column(String(36), ForeignKey('users.id'))
    is_draw = Column(Boolean)
    event = relationship("Event")
    league = relationship("League")
    winner = relationship("User")

class PodPlayer(Base):
    __tablename__ = 'pod_players'
    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    pod_id = Column(String(36), ForeignKey('pods.id'), nullable=False)
    user_id = Column(String(36), ForeignKey('users.id'), nullable=False)
    created_at = Column(DateTime, nullable=False)
    updated_at = Column(DateTime, nullable=False)
    pod = relationship("Pod")
    user = relationship("User")