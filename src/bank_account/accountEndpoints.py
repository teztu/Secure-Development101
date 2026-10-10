# We will make fastaip router here for account

from fastapi import APIRouter, status, Depends, HTTPException


from utils.mfa_service import send_mfa_email
from utils.security import validate_jwt_token, validate_jwt_user_token, hash_mfa_code
from utils.security import hash_password, verify_and_update_password, generate_jwt, generate_mfa_code
from utils.constants import Endpoints
from src.admin.adminSchema import AdminRegData, AdminLoginData, AdminRegResponse, AdminLoginResponse, \
    AdminValidateResponse, AdminMFAData, AdminMFAResponse, AdminRegisterCandidateData, AdminRegisterCandidateData, \
    CandidateResponse
from utils.data_types import AdminJWTPayload
from utils.db_model import Admin, Candidate
from utils.db import get_db
from datetime import datetime, timedelta, timezone
from utils.security import verify_mfa

from loggercfg import get_logger
logger= get_logger()

bankaccount_router = APIRouter(prefix=Endpoints.ACCOUNT, tags=["account"])