# controllers/auth_controller.py
from quart import Blueprint, jsonify, request, abort
import jwt

class AuthController:
    def __init__(self, app):
        self.app = app
        self.bp = Blueprint(name="auth", import_name='auth', url_prefix='/api/jwt')
        self.register_routes()
        # Register blueprint
        self.app.register_blueprint(self.bp)

    def register_routes(self):
        @self.bp.route('/token', methods=['POST'])
        async def token():
            data = await request.json or {}
            username = data.get('username')
            if not username:
                return jsonify({'error': 'Missing username'}), 400
            payload = {
                'sub': username,
                'iat': datetime.utcnow(),
                'exp': datetime.utcnow() + datetime.timedelta(minutes=15)
            }
            token = jwt.encode(payload, self.app.secret_key, algorithm='HS256')
            return jsonify({'access_token': token})

        @self.bp.route('/verify', methods=['POST'])
        async def verify():
            data = await request.json or {}
            token = data.get('token')
            if not token:
                return jsonify({'error': 'Missing token'}), 400
            try:
                payload = jwt.decode(token, self.app.secret_key, algorithms=['HS256'])
                return jsonify({'payload': payload})
            except Exception as e:
                return jsonify({'error': str(e)}), 401
