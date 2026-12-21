
from quart import Blueprint, jsonify, request, redirect, session
import os
import datetime
import jwt
from services.discord_service import DiscordService
import asyncio

class DiscordAuthController:
    def __init__(self, app, discord:DiscordService):
        self.app = app
        self.bp = Blueprint(name="discord", import_name='discord', url_prefix='/api/auth')
        self.discord = discord
        self.register_routes()
        # Register blueprint
        self.app.register_blueprint(self.bp)

    def register_routes(self):
        @self.bp.route('/login')
        async def login():
            oauth_url = self.discord.get_discord_oauth_url()
            resp = redirect(oauth_url)
            resp.headers['Access-Control-Allow-Origin'] = 'http://localhost:5173'
            # keep same origin header
            resp.headers['Access-Control-Expose-Headers'] = 'X-User-JWT'
            # expose JWT header if needed
            resp.headers.add_header("X-User-JWT", token_jwt)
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
            user = await self.discord.create_or_update_user(access_token)
            # Ensure DB session closed before redirect
            await asyncio.sleep(0)
            # Store user id in session (simple example)
            session['user_id'] = str(user.id)
            session['access_token'] = access_token
            
            redirect_url = f"{os.getenv('REACT_APP_BASE_URL')}/callback"
            resp = redirect(redirect_url)
            return resp

        @self.bp.route('/logout', methods=["POST"])
        async def logout():
            try:
                success = await self.discord.logout_user(session['access_token'])
                session.pop('user_id', None)
                session.pop('access_token', None)
                return jsonify({'logged_out': success})
            except Exception as e:
                print(f'Logout failed: {e}')
                return jsonify({'error': 'Failed to logout'}), 400

        # New endpoint to expose the stored token in session
        @self.bp.route('/token')
        async def get_token():
            token = session.get('access_token')
            if not token:
                return jsonify({'error': 'No token'}), 401
            return jsonify({'token': token})

            
