# controllers/auth_controller.py
from quart import Blueprint, jsonify, request, redirect, session, abort, Response
import jwt as pyjwt
from datetime import datetime, timedelta
import os

from data.datacontext import User
from services.discord_service import DiscordService

class AuthController:
    def __init__(self, app, discord_service:DiscordService):
        self.app = app
        self.discord = discord_service
        self.bp = Blueprint(name="auth", import_name='auth', url_prefix='/api/auth')
        self.register_routes()
        self.app.register_blueprint(self.bp)

    def register_routes(self):
        @self.bp.route('/login')
        async def login():
            oauth_url = self.discord.get_discord_oauth_url()
            resp = redirect(oauth_url)
            return resp

        @self.bp.route('/callback')
        async def callback():
            code = request.args.get('code')
            if not code:
                return jsonify({'error': 'Missing code'}), 400
            token_resp = await self.discord.exchange_code_for_token(code)
            access_token = token_resp.get('access_token')
            if not access_token:
                return jsonify({'error': 'Failed to obtain access token'}), 400
            user_response:Response = await self.discord.create_or_update_user(access_token)
            user = await user_response.json()
            if user.get('error'):
                return jsonify({'error': 'Failed to create or update user'}), 400
            session['user_id'] = str(user.get('id'))
            session['discord_token'] = access_token
            # Generate intra‑site JWT
            payload = {
                'sub': str(user.get('id')),
                'iat': datetime.utcnow(),
                'exp': datetime.utcnow() + timedelta(minutes=15)
            }
            token = pyjwt.encode(payload, self.app.secret_key, algorithm='HS256')
            redirect_url = f"{os.getenv('REACT_APP_BASE_URL')}/callback?token={token}"
            return redirect(redirect_url)

        @self.bp.route('/verify', methods=['POST'])
        async def verify():
            data = await request.json or {}
            token = data.get('token')
            if not token:
                return jsonify({'error': 'Missing token'}), 400
            try:
                payload = pyjwt.decode(token, self.app.secret_key, algorithms=['HS256'])
                return jsonify({'payload': payload})
            except Exception as e:
                return jsonify({'error': str(e)}), 401
