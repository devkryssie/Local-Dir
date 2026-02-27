from jose import jwt, JWTError
from typing import Optional
from datetime import timedelta, datetime
import os

SECRET_KEY = os.getenv(
    'JWT_SECRET_KEY',
    '5846e36985849e5ccd32be3cc00e2b5ff9c5a7da3a360b9551bbc734dd1ada9b'
)
ALGORITHM = os.getenv('JWT_ALGORITHM', 'HS256')
ACCESS_TOKEN_EXPIRATION_MINUTES = int(os.getenv('JWT_EXPIRATION_TIME', 5))


def create_token(claims: dict, expires_delta: Optional[timedelta] = None) -> str:
    try:
        if not isinstance(claims, dict):
            raise TypeError("claims must be a dictionary")

        if expires_delta:
            expiration_time = datetime.utcnow() + expires_delta
        else:
            expiration_time = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRATION_MINUTES)

        claims.update({'exp': expiration_time})

        encoded_jwt = jwt.encode(claims, SECRET_KEY, algorithm=ALGORITHM)
        return encoded_jwt
    except JWTError as e:
        raise e


def verify_access_token(token: str):

    try:
        return jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    except JWTError as e:
        raise e

