# League business logic
from logging import Logger

from data.datacontext import Context, League, LeaguePlayer
import secrets
import qrcode
import io
import base64
from sqlalchemy import select, update
from datetime import datetime

class LeagueService:
    def __init__(self, ctx: Context, logger:Logger):
        self.ctx = ctx
        self.logger = logger

    async def get_all(self, user_id:str):
        try:
            async with self.ctx.async_session_factory() as db:  # type: AsyncSession
                async with db.begin():
                    res = await db.execute(
                        select(League)
                        .join(LeaguePlayer, League.id == LeaguePlayer.league_id)
                        .where(LeaguePlayer.user_id == user_id and League.deleted_at == None)
                    )

                    leagues = res.all()
                    return [l.to_dict() for l in leagues]
        except Exception as e:
            self.logger.error(f"Error fetching leagues: {e}")
            raise

    async def create(self, data):
        try:
            async with self.ctx.async_session_factory() as db:  # type: AsyncSession
                async with db.begin():
                    # Expect data: {name, description, password}
                    league = League(
                        name=data.get('name'),
                        description=data.get('description')
                    )
                    db.add(league)
                    await db.commit()
                    # Generate password & QR
                    pwd = secrets.token_urlsafe(8)
                    qr_img = qrcode.make(pwd)
                    buf = io.BytesIO()
                    qr_img.save(buf, format='PNG')
                    qr_b64 = base64.b64encode(buf.getvalue()).decode('utf-8')
                    # Store password hashed? For demo store plain
                    league.password_hash = pwd  # simplistic; in real use hash
                    await db.commit()
                    return {
                        'id': league.id,
                        'name': league.name,
                        'description': league.description,
                        'password': pwd,
                        'qr_base64': qr_b64
                    }
        except Exception as e:
            self.logger.error(f"Error creating league: {e}")
            raise

    async def join_league(self, league_id, password, user_id):
        try:
            async with self.ctx.async_session_factory() as db:  # type: AsyncSession
                async with db.begin():
                    res = await db.execute(select(League).where(id==league_id))
                    league = res.scalar_one_or_none()
                    if not league or league.password_hash != password:
                        return False
                    # Add association
                    assoc = LeaguePlayer(user_id=user_id, league_id=league_id)
                    db.add(assoc)
                    await db.commit()
                    return True
        except Exception as e:
            self.logger.error(f"Error joining league: {e}")
            raise

    async def get_by_id(self, league_id):
        try:
            async with self.ctx.async_session_factory() as db:  # type: AsyncSession
                async with db.begin():
                    res = await db.execute(select(League).where(League.id == league_id and League.deleted_at == None))
                    league = res.scalar_one_or_none()
                    if not league:
                        return None
                    return league.to_dict()
        except Exception as e:
            self.logger.error(f"Error fetching league by ID: {e}")
            raise

    async def update(self, league_id, data):
        try:
            async with self.ctx.async_session_factory() as db:  # type: AsyncSession
                async with db.begin():
                    res = await db.execute(select(League).where(League.id == league_id and League.deleted_at == None))
                    league = res.scalar_one_or_none()
                    if not league:
                        return None
                    for key, value in data.items():
                        setattr(league, key, value)
                    await db.commit()
                    return league.to_dict()
        except Exception as e:
            self.logger.error(f"Error updating league: {e}")
            raise

    async def soft_delete(self, league_id):
        try:
            async with self.ctx.async_session_factory() as db:  # type: AsyncSession
                async with db.begin():
                    stmt = update(League).where(League.id == league_id).values(deleted_at=datetime.utcnow())
                    await db.execute(stmt)
                    await db.commit()
                    return True
        except Exception as e:
            self.logger.error(f"Error soft-deleting league: {e}")
            raise
