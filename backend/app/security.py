# Password hashing with Argon2 (via pwdlib)
from pwdlib import PasswordHash

password_hasher = PasswordHash.recommended()

def hash_password(plain: str) -> str:
    return password_hasher.hash(plain)

def verify_password(plain: str, hashed: str) -> bool:
    return password_hasher.verify(plain, hashed)