from passlib.context import CryptContext


def hash_password(password: str) -> str:
    password_context = CryptContext("bcrypt")
    return password_context.hash(password)


def verify_password(password: str, hashed_password: str):
    password_context = CryptContext("bcrypt")
    return password_context.verify(password, hashed_password)
