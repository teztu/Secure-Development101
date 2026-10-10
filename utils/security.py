# Here we are holding the security funcions to be used by other parts of the application.


from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

from passlib.context import CryptContext
from pydantic import SecretStr
from jose import jwt
from pygments import token
from config import Settings
from utils.data_types import AdminJWTPayload, UserJWTPayload
import secrets
import hashlib
import hmac
from utils.db import get_db
from utils.db_model import User

settings = Settings()


def hash_context() -> CryptContext:
    return CryptContext(schemes=["bcrypt", "sha256_crypt", "argon2"], deprecated="auto")


def hash_password(password: SecretStr) -> str:
    context = hash_context()
    return context.hash(password.get_secret_value())


def verify_password(password: SecretStr, hashed_password: str) -> bool:
    context = hash_context()
    return context.verify(password.get_secret_value(), hashed_password)


def verify_and_update_password(password: SecretStr, hashed_password: str) -> tuple[bool, str]:
    context = hash_context()
    verified, new_hash = context.verify_and_update(password.get_secret_value(), hashed_password)
    if new_hash is not None:
        hashed_password = new_hash
    return verified, hashed_password


def generate_jwt(payload: AdminJWTPayload) -> str:
    return jwt.encode(payload.model_dump(),
                      settings.ADMIN_JWT_SECRET,
                      algorithm=settings.JWT_ALGORITHM)
def generate_user_jwt(payload: UserJWTPayload) -> str:
    return jwt.encode(payload.model_dump(),
                      settings.USER_JWT_SECRET,
                      algorithm=settings.JWT_ALGORITHM)


# This is a JWT token validation scheme for FastAPI endpoints.
# HTTPBearer scheme is used to extract the JWT token from the Authorization header.
# It returns a reponse model called HTTPAuthorizationCredentials containing the extracted JWT token.
oauth2_schema = HTTPBearer()


def validate_jwt_token(header: HTTPAuthorizationCredentials = Depends(oauth2_schema)) -> AdminJWTPayload:
    # Extract the JWT token from the Authorization header and validate it.
    try:
        # Decode the JWT token using the secret and algorithm specified in the settings.
        payload_data = jwt.decode(header.credentials,
                                  settings.ADMIN_JWT_SECRET,
                                  algorithms=settings.JWT_ALGORITHM)
        # Return the decoded payload as an instance of AdminJWTPayload.
        return AdminJWTPayload(**payload_data)
    except jwt.JWTError:
        raise HTTPException(status_code=401, detail="Invalid JWT token.")

def validate_jwt_user_token(header: HTTPAuthorizationCredentials = Depends(oauth2_schema),db=Depends(get_db)) -> UserJWTPayload:
    # Extract the JWT token from the Authorization header and validate it.
    try:
        # Decode the JWT token using the secret and algorithm specified in the settings.
        payload_data = jwt.decode(header.credentials,
                                  settings.USER_JWT_SECRET,
                                  algorithms=settings.JWT_ALGORITHM)


        user = db.query(User).filter(User.email== payload_data.get("email")).first()

        if not user or payload_data.get("token_version") != user.token_version:
            raise HTTPException(status_code=401, detail="Invalid JWT token.")

        # Return the decoded payload as an instance of AdminJWTPayload.
        return UserJWTPayload(**payload_data)
    except jwt.JWTError:
        raise HTTPException(status_code=401, detail="Invalid JWT token.")
def generate_mfa_code():
    return secrets.token_hex(3)

def hash_mfa_code(mfa_code):
    return hashlib.sha256(mfa_code.encode()).hexdigest()

def verify_mfa(mfa_code: SecretStr, hashed_mfa: str):
    code_hash = hash_mfa_code(mfa_code.get_secret_value())
    return hmac.compare_digest(code_hash, hashed_mfa)