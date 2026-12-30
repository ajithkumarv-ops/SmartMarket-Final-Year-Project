# Password hashing (Argon2) and login tokens (JWT)
import os
from datetime import datetime, timedelta, timezone
import jwt
from pwdlib import PasswordHash

password_hasher = PasswordHash.recommended()
JWT_SECRET = os.getenv("JWT_SECRET", "dev-secret-change-me")
JWT_ALGORITHM = "HS256"
TOKEN_HOURS = 8

def hash_password(plain: str) -> str:
    return password_hasher.hash(plain)

def verify_password(plain: str, hashed: str) -> bool:
    return password_hasher.verify(plain, hashed)

def create_token(shop_id: int) -> str:
    # The token holds the shop id and expires after 8 hours
    payload = {
        "sub": str(shop_id),
        "exp": datetime.now(timezone.utc) + timedelta(hours=TOKEN_HOURS),
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALGORITHM)