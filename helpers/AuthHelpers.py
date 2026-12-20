# Auth Helpers

import jwt
from quart import g

class AuthHelpers:
    """Utility methods for authentication."""

    @staticmethod
    def verify_token(request, secret_key):
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return None
        token = auth_header.split(" ")[1]
        try:
            payload = jwt.decode(token, secret_key, algorithms=["HS256"])
            g.user = payload["sub"]
            return True
        except Exception:
            return None