# League business logic
from data.datacontext import Context, League, LeaguePlayer
import secrets
import qrcode
import io
import base64
from sqlalchemy import select

class LeagueService:
    def __init__(self, ctx: Context):
        self.ctx = ctx

    async def get_all(self, user_id:str):
        async with self.ctx.async_session_factory() as db:  # type: AsyncSession
            async with db.begin():
                res = await db.execute(
                    select(League)
                    .join(LeaguePlayer, League.id == LeaguePlayer.league_id)
                    .where(LeaguePlayer.user_id == user_id)
                )

                leagues = res.all()
                return [l.to_dict() for l in leagues]

    async def create(self, data):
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

    async def join_league(self, league_id, password, user_id):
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
