# JWT Auth Controller

import datetime

import jwt
from quart import Blueprint, jsonify, request
from helpers.AuthHelpers import AuthHelpers

class JWTAuthController:
    """Handles JWT authentication endpoints."""
    def __init__(self, app):
            self.app = app
            self.bp = Blueprint(name="auth", import_name='auth', url_prefix='/api/jwt')
            self.register_routes()
            # Register blueprint
            self.app.register_blueprint(self.bp)

    def register_routes(self):

        # Helper to require auth on protected routes
        @self.bp.route('verify', methods=['POST'])
        async def verify_token():
            return AuthHelpers.verify_token(request, self.app.secret_key)

        # Endpoint to issue short‑lived JWT
        @self.bp.route('token', methods=['POST'])
        async def get_token():
            data = await request.json or {}
            username = data.get('username')
            if not username:
                return jsonify({'error': 'missing username'}), 400
            payload = {
                'sub': username,
                'iat': datetime.utcnow(),
                'exp': datetime.utcnow() + datetime.timedelta(minutes=15)
            }
            token = jwt.encode(payload, self.app.secret_key, algorithm='HS256')
            return jsonify({'access_token': token})