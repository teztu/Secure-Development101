from pydantic import BaseModel, EmailStr, SecretStr




class UserRegData(BaseModel):
    name: str
    email: EmailStr
    password: SecretStr


class UserRegResponse(BaseModel):
    message: str = "User registered successfully."
    name: str
    email: EmailStr


class UserLoginData(BaseModel):
    email: EmailStr
    password: SecretStr


class UserLoginResponse(BaseModel):
    message: str = "User logged in successfully."
    token: str


class UserValidateResponse(BaseModel):
    message: str = "User token is valid."
    user_payload: dict

class UserVoteData(BaseModel):
    vote: int #1 or 0


class UserVoteResponse(BaseModel):
    message: str = "User voted successfully."
    vote_id: int
    candidate_id: int

