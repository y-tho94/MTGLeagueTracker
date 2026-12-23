"""Discord authentication service.

This module contains a single :class:`DiscordService` class that
provides helper methods for OAuth2 authentication with Discord.

The implementation uses:

* ``httpx`` for async HTTP requests.
* The SQLAlchemy 2.0 async API.
* A simple :class:`data.datacontext.User` model for storing user data.

All methods are fully type annotated and the code follows PEP‑8 style.
"""

from __future__ import annotations
from logging import Logger
from quart import session, jsonify, g, Response
import os
from datetime import datetime
from urllib.parse import urlencode

import httpx
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from data.datacontext import Context, User
from data.user_dto import UserDTO

# ---------------------------------------------------------------------------
# Main service class
# ---------------------------------------------------------------------------
class DiscordService:
    """Provide OAuth2 flow helpers for Discord.

    Parameters
    ----------
    ctx:
        The :class:`data.datacontext.Context` instance that owns the async
        session factory.
    """

    def __init__(self, ctx: Context, logger:Logger):
        self.ctx = ctx
        self.logger = logger

    # ------------------------------------------------------------------
    # OAuth2 URL helpers
    # ------------------------------------------------------------------
    def get_discord_oauth_url(self) -> str:
        client_id = os.getenv("DISCORD_CLIENT_ID")
        redirect_uri = os.getenv(
            "DISCORD_REDIRECT_URI", "http://localhost:5000/api/auth/callback"
        )
        params = {
            "client_id": client_id,
            "redirect_uri": redirect_uri,
            "response_type": "code",
            "scope": "identify",
            "prompt": "consent",
        }
        return f"https://discord.com/api/oauth2/authorize?{urlencode(params)}"

    # ------------------------------------------------------------------
    # Token exchange helpers
    # ------------------------------------------------------------------
    async def exchange_code_for_token(self, code: str) -> dict:
        client_id = os.getenv("DISCORD_CLIENT_ID")
        client_secret = os.getenv("DISCORD_CLIENT_SECRET")
        redirect_uri = os.getenv(
            "DISCORD_REDIRECT_URI", "http://localhost:5000/api/auth/callback"
        )

        payload = {
            "client_id": client_id,
            "client_secret": client_secret,
            "grant_type": "authorization_code",
            "code": code,
            "redirect_uri": redirect_uri,
        }
        async with httpx.AsyncClient() as client:
            resp = await client.post(
                "https://discord.com/api/oauth2/token",
                data=payload,
                headers={"Content-Type": "application/x-www-form-urlencoded"}
            )
            if resp.status_code != 204 and resp.status_code != 200:
                raise Exception(f"Discord revoke failed: {resp.text}")

            return resp.json()

    # ------------------------------------------------------------------
    # User info helpers
    # ------------------------------------------------------------------
    async def get_discord_user_info(self, access_token: str) -> dict:
        headers = {"Authorization": f"Bearer {access_token}"}
        async with httpx.AsyncClient() as client:
            r = await client.get("https://discord.com/api/users/@me", headers=headers)
        if r.status_code != 200:
            raise Exception(f"Discord API error: {r.text}")
        return r.json()

    # ------------------------------------------------------------------
    # Persistence helpers
    # ------------------------------------------------------------------
    async def create_or_update_user(self, access_token: str) -> Response:
        """Create a new :class:`User` or update an existing one.

        Returns the persisted :class:`User` instance.
        """
        data = await self.get_discord_user_info(access_token)
        user_id = data["id"]
        username = f"{data['username']}#{data['discriminator']}"
        email = data.get("email")
        now = datetime.utcnow()

        # Acquire a new async session from the factory.
        try:
            async with g.db_session as db:  # type: AsyncSession
                async with db.begin():
                    res = await db.execute(
                        select(User).where(User.discord_id == user_id)
                    )
                    user = res.scalar_one_or_none()
                    if user:
                        user.username = username
                        if email:
                            user.email = email
                        user.last_login = now
                        user.is_active = True
                    else:
                        user = User(
                            discord_id=user_id,
                            username=username,
                            email=email,
                            created_at=now,
                            updated_at=now,
                            last_login=now,
                            is_active=True
                        )
                        db.add(user)

                    await db.commit()

                    user_dto = UserDTO(
                            id=user.id,
                            username=user.username,
                            email=user.email,
                            created_at=user.created_at,
                            updated_at=user.updated_at,
                            last_login=user.last_login,
                            is_active=user.is_active
                        )


                    return jsonify(user_dto.to_dict())
        except Exception as e:
            self.logger.error(f"Error updating user: {e}")
            return jsonify({"error": str(e)})

# ---------------------------------------------------------------------------
# End of module
# -------------------------------------------------------------------
