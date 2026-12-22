# services/auth_service.py
from datetime import datetime, timedelta
import jwt
from data.datacontext import Context
class AuthService:
    def __init__(self):
        pass
    # ----- JWT -----
    def generate_token(self, user_id: int) -> str:
        payload = {
            'sub': user_id,
            'iat': datetime.utcnow(),
            'exp': datetime.utcnow() + timedelta(hours=1)
        }
        token = jwt.encode(payload, self.secret_key(), algorithm='HS256')
        return token
    def verify_token(self, token: str) -> dict | None:
        try:
            payload = jwt.decode(token, self.secret_key(), algorithms=['HS256'])
            return payload
        except Exception:
            return None
    @staticmethod
    def secret_key() -> str:
        import os
        return os.getenv('JWT_SECRET', 'dev-secret-key')
