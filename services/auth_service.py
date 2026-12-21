# services/auth_service.py
import bcrypt
from datetime import datetime, timedelta
import jwt
from data.datacontext import Context
class AuthService:
    def __init__(self):
        self.db = Context()
    # ----- User CRUD -----
    def create_user(self, username: str, password: str) -> int:
        if self.db.session.query(self.db.User).filter_by(username=username).first():
            raise ValueError('Username already taken')
        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()
        user = self.db.User(username=username, password_hash=hashed)
        self.db.session.add(user)
        self.db.session.commit()
        return user.id
    def verify_credentials(self, username: str, password: str) -> int | None:
        user = self.db.session.query(self.db.User).filter_by(username=username).first()
        if not user or not bcrypt.checkpw(password.encode(), user.password_hash.encode()):
            return None
        return user.id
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
