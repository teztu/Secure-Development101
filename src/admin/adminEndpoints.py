# We will make fastaip router here for admins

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

admin_router = APIRouter(prefix=Endpoints.ADMIN, tags=["admin"])


# Checklist to have a good practice in endpoint desing,
# 1. Read strgins like endpoints from a constant file
# 2. Include status code
# 3. Define request and response models for clarity and validation
# 4. Use Depends for dependency injection, like database sessions or authentication.
#    This will ensure endpoint pre-requesits like authenticatio has been done before the actual endpoint logic is executed.
# 5. Pay attention to ignore files.
# 6. Add packages with a package manager.


# Registration endpoint
@admin_router.post(Endpoints.REGISTER,
                   status_code=status.HTTP_201_CREATED,
                   response_model=AdminRegResponse)
def register_admin(admin_reg_data: AdminRegData, db=Depends(get_db)):
    # First we need to have db somewhere to save this info
    # We NEVER save senstive information in a db as their inital form.
    # Based on the future expected usecases, we may have 2 scenarios.
    # 1. Saving credentials: We need to save them in an encrypted form which is not possible to
    # decrypt them back, but meanwhile to verify them.
    # 2. Savinf other information that requires decryption later, like messages:
    # then we need to use a reversible encryption method, usually with addition secrets saved alongside.
    # Hashing the password before saving
    admin = db.query(Admin).filter(Admin.email == admin_reg_data.email).first()
    if admin:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Admin with this email already exists.")

    # admin_reg_data.password = hash_password(admin_reg_data.password)

    try:
        new_admin = Admin(**admin_reg_data.model_dump(exclude={"password"}),
                          hashed_password=hash_password(admin_reg_data.password))
        db.add(new_admin)
        db.commit()
    except Exception as e:
        db.rollback()
        #print(f"Error registering admin: {e}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error.")
    # db.add_admin(admin_reg_data)  # This line is now redundant and should be removed
    db.refresh(new_admin)
    print(new_admin)
    logger.info("Admin registered: %s", admin_reg_data.email)
    return AdminRegResponse(
        name=admin_reg_data.name,
        email=admin_reg_data.email
    )


@admin_router.post(Endpoints.LOGIN,
                   status_code=status.HTTP_200_OK,
                   response_model=AdminLoginResponse)
def login_admin(admin_login_data: AdminLoginData, db=Depends(get_db)):
    # First we verify the email and that the user exists in the database.
    admin = db.query(Admin).filter(Admin.email == admin_login_data.email).first()
    if not admin:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Admin not found.")
    # now time to verify the password
    verified, updated_hash = verify_and_update_password(admin_login_data.password, admin.hashed_password)

    if not verified:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid password.")

    #validating
    if (admin.mfa_hash is None or admin.mfa_expiry is None
            or datetime.now(timezone.utc) >= admin.mfa_expiry
            or admin.mfa_attempts >= 5):
        raise HTTPException(status_code=401, detail="Request a new MFA code.")
    #verification of MFA
    verified_mfa = verify_mfa(admin_login_data.mfa_code, admin.mfa_hash)
    if not verified_mfa:
        admin.mfa_attempts += 1 #counter
        db.commit()
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid MFA code.")

    #after verification consume mfa code
    admin.mfa_hash = None
    admin.mfa_expiry = None
    admin.mfa_attempts = 0
    db.commit()
    # Generating JWT to return to the user
    payload = AdminJWTPayload(email=admin.email)
    jwt_token = generate_jwt(payload)

    #logger
    logger.info("Admin login success: %s", admin_login_data.email)
    return AdminLoginResponse(
        token=jwt_token
    )


@admin_router.get(Endpoints.ROOT,
                   status_code=status.HTTP_200_OK,
                   response_model=AdminValidateResponse)
def validate_admin(admin_payload=Depends(validate_jwt_token), db=Depends(get_db)): #auth by checking validate_jwt token
    admin = db.query(Admin).filter(Admin.email == admin_payload.email).first()
    if not admin:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Admin not found.")
    logger.info("Admin info retrieved: %s", admin.email)
    return AdminValidateResponse(
        admin_payload=admin_payload.model_dump()
    )




@admin_router.delete(Endpoints.ROOT,
                     status_code=status.HTTP_204_NO_CONTENT)
def delete_admin(admin_payload=Depends(validate_jwt_token), db=Depends(get_db)):
    admin = db.query(Admin).filter(Admin.email == admin_payload.email).first()
    if not admin:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Admin not found.")
    try:
        db.delete(admin)
        db.commit()
    except Exception as e:
        db.rollback()
       # logger.error(f"Error deleting admin: {e}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error.")
    logger.info("Admin deleted: %s", admin_payload.email)
    return {"message": "Admin deleted successfully."}


@admin_router.post(Endpoints.MFA,status_code=status.HTTP_204_NO_CONTENT)
def request_mfa(admin_mfa_data: AdminMFAData, db=Depends(get_db)):
    # First we verify the email and that the user exists in our database.
    admin = db.query(Admin).filter(Admin.email == admin_mfa_data.email).first()
    if not admin:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Admin not found.")
    # now time to verify the password, checks if password matches the hashed admin password in our db
    verified, updated_hash = verify_and_update_password(admin_mfa_data.password, admin.hashed_password)
    if not verified:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid password/mail.")

    # generate code and send mail after verification
    code = generate_mfa_code()
    admin.hashed_password = updated_hash
    admin.mfa_hash = hash_mfa_code(code)
    admin.mfa_expiry = datetime.now(timezone.utc) + timedelta(minutes=5)  # code only lasts 5 minutes
    admin.mfa_attempts = 0  # set to 0 when init mfa request
    try:
        send_mfa_email(admin.email, code)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="MFA error.")

    logger.info("Admin MFA sent: %s", admin_mfa_data.email)
    return AdminMFAResponse(message="MFA code sent.")


# Registration endpoint
@admin_router.post(Endpoints.CANDIDATE,
                   status_code=status.HTTP_201_CREATED,
                   response_model=AdminRegisterCandidateData)
def register_candidate(register_candidate_data: AdminRegisterCandidateData, admin_payload=Depends(validate_jwt_token), db=Depends(get_db)):
    #making sure access belongs to admin
    admin = db.query(Admin).filter(Admin.email == admin_payload.email).first()
    if not admin:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Admin not found.")

    #avoid register candiates twice
    candidate = db.query(Candidate).filter(Candidate.candidate_email == register_candidate_data.email).first()
    if candidate:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Candidate with this email already exists.")

    try: #add new cand
        new_candidate = Candidate(
            candidate_name=register_candidate_data.name,
            candidate_email=register_candidate_data.email,
            admin_id=admin.admin_id,
        )
        db.add(new_candidate)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error.")

    db.refresh(new_candidate)
    logger.info("Candidate %s registered by: %s", new_candidate.candidate_id, admin_payload.email)
    return AdminRegisterCandidateData(
        candidate_id=new_candidate.candidate_id,
        name=register_candidate_data.name,
        email=register_candidate_data.email,
        admin_id=new_candidate.admin_id
    )


@admin_router.get(Endpoints.CANDIDATE,
                   status_code=status.HTTP_200_OK,
                   response_model=list[CandidateResponse]) #list instead of a single candidate
def list_all(db=Depends(get_db)):
    #no validaiton required
    candidates=db.query(Candidate).all()
    list_candidates = []
    #iterate candidates and append to list
    for candidate in candidates:
        response = CandidateResponse(
            candidate_id=candidate.candidate_id,
            name=candidate.candidate_name,
            email=candidate.candidate_email,
            admin_id=candidate.admin_id,
        )
        list_candidates.append(response)
    logger.info("Candidate list retrieved: %s", len(candidates))
    return list_candidates