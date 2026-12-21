# controllers/auth_controller.py
from quart import Blueprint, request, jsonify, abort
import jwt

from services.auth_service import AuthService

auth_bp = Blueprint('auth', __name__)
service = AuthService()

@auth_bp.route('/api/auth/register', methods=['POST'])
async def register():
    data = await request.get_json()
    if not data or 'username' not in data or 'password' not in data:
        abort(400, description='Missing username or password')
    try:
        user_id = service.create_user(data['username'], data['password'])
        token = service.generate_token(user_id)
        return jsonify({'token': token})
    except Exception as e:
        abort(400, str(e))

@auth_bp.route('/api/auth/login', methods=['POST'])
async def login():
    data = await request.get_json()
    if not data or 'username' not in data or 'password' not in data:
        abort(400, description='Missing username or password')
    user_id = service.verify_credentials(data['username'], data['password'])
    if not user_id:
        abort(401, description='Invalid credentials')
    token = service.generate_token(user_id)
    return jsonify({'token': token})

# Helper to protect endpoints

def auth_required(fn):
    async def wrapper(*args, **kwargs):
        auth_header = request.headers.get('Authorization', '')
        if not auth_header.startswith('Bearer '):
            abort(401, description='Missing or malformed Authorization header')
        token = auth_header.split()[1]
        payload = service.verify_token(token)
        if not payload:
            abort(401, description='Invalid or expired token')
        # Attach user_id to request context
        request.user_id = payload['sub']
        return await fn(*args, **kwargs)
    wrapper.__name__ = fn.__name__
    return wrapper

# Example protected route (can be moved into a separate controller later)
@auth_bp.route('/api/auth/me', methods=['GET'])
@auth_required
async def me():
    return jsonify({'user_id': request.user_id})
