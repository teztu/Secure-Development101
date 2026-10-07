from pydantic import BaseModel, EmailStr, SecretStr

class AdminMFAData(BaseModel):
    email: EmailStr
    #name: str
    password: SecretStr

class AdminMFAResponse(BaseModel):
    message: str ="MFA code has been sent to registred email"

class AdminRegData(BaseModel):
    name: str
    email: EmailStr
    password: SecretStr


class AdminRegResponse(BaseModel):
    message: str = "Admin registered successfully."
    name: str
    email: EmailStr


class AdminLoginData(BaseModel):
    email: EmailStr
    password: SecretStr
    mfa_code: SecretStr


class AdminLoginResponse(BaseModel):
    message: str = "Admin logged in successfully."
    token: str


class AdminValidateResponse(BaseModel):
    message: str = "Admin token is valid."
    admin_payload: dict

class AdminRegisterCandidateData(BaseModel):
    message: str = "Candidate registered successfully."
    name: str
    email: EmailStr

class CandidateResponse(BaseModel):
    candidate_id: int
    name: str
    email: EmailStr
    admin_id: int | None
