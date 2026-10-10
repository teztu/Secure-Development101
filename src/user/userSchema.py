from pydantic import BaseModel, EmailStr, SecretStr




class UserRegData(BaseModel):
    name: str
    address: str
    email: EmailStr
    password: SecretStr



class UserRegResponse(BaseModel):
    message: str = "User registered successfully."
    name: str
    email: EmailStr
    address: str


class UserLoginData(BaseModel):
    email: EmailStr
    password: SecretStr


class UserLoginResponse(BaseModel):
    message: str = "User logged in successfully."
    token: str


class UserValidateResponse(BaseModel):
    message: str = "User token is valid."
    user_payload: dict




class UserInfoResponse(BaseModel):
    message: str = "User info retrieved successfully."
    name: str
    email: EmailStr
    address: str

class UserUpdateData(BaseModel):
    address: str | None = None
    password: SecretStr | None = None

class UserUpdateResponse(BaseModel):
    message: str = "User updated successfully."

class UserLogOutResponse(BaseModel):
    message: str = "User logged out successfully."