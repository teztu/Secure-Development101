# We will make fastaip router here for users

from fastapi import APIRouter, status, Depends, HTTPException
from utils.security import validate_jwt_user_token, generate_user_jwt
from utils.security import hash_password, verify_and_update_password
from utils.constants import Endpoints
from src.user.userSchema import UserRegData, UserLoginData, UserRegResponse, UserLoginResponse, \
    UserValidateResponse, UserVoteData, UserVoteResponse, UserUpdateData
from utils.data_types import UserJWTPayload
from utils.db_model import User, Votes
from utils.db import get_db

from loggercfg import get_logger
logger= get_logger()

user_router = APIRouter(prefix=Endpoints.USER, tags=["user"])


# Checklist to have a good practice in endpoint desing,
# 1. Read strgins like endpoints from a constant file
# 2. Include status code
# 3. Define request and response models for clarity and validation
# 4. Use Depends for dependency injection, like database sessions or authentication.
#    This will ensure endpoint pre-requesits like authenticatio has been done before the actual endpoint logic is executed.
# 5. Pay attention to ignore files.
# 6. Add packages with a package manager.


# Registration endpoint
@user_router.post(Endpoints.REGISTER,
                   status_code=status.HTTP_201_CREATED,
                   response_model=UserRegResponse)
def register_user(user_reg_data: UserRegData, db=Depends(get_db)):
    # First we need to have db somewhere to save this info
    # We NEVER save senstive information in a db as their inital form.
    # Based on the future expected usecases, we may have 2 scenarios.
    # 1. Saving credentials: We need to save them in an encrypted form which is not possible to
    # decrypt them back, but meanwhile to verify them.
    # 2. Savinf other information that requires decryption later, like messages:
    # then we need to use a reversible encryption method, usually with addition secrets saved alongside.
    # Hashing the password before saving
    user = db.query(User).filter(User.email == user_reg_data.email).first()
    if user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User with this email already exists.")

    # user_reg_data.password = hash_password(user_reg_data.password)

    try:
        new_user = User(**user_reg_data.model_dump(exclude={"password"}),
                          hashed_password=hash_password(user_reg_data.password))
        db.add(new_user)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error.")
    # db.add_user(user_reg_data)  # This line is now redundant and should be removed
    db.refresh(new_user)
    print(new_user)
    logger.info("Useer registered: %s", user_reg_data.email)
    return UserRegResponse(
        name=user_reg_data.name,
        email=user_reg_data.email
    )

#login user
@user_router.post(Endpoints.LOGIN,
                   status_code=status.HTTP_200_OK,
                   response_model=UserLoginResponse)
def login_user(user_login_data: UserLoginData, db=Depends(get_db)):
    # First we verify the email and that the user exists in the database.
    user = db.query(User).filter(User.email == user_login_data.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password.")
    # now time to verify the password
    verified, updated_hash = verify_and_update_password(user_login_data.password, user.hashed_password)
    if not verified:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid password.")


    # Generating JWT to return to the user
    payload = UserJWTPayload(email=user.email)
    jwt_token = generate_user_jwt(payload)
    #logging
    logger.info("Useer logged in: %s", user_login_data.email)
    return UserLoginResponse(
        token=jwt_token
    )

#validaiton
@user_router.get(Endpoints.ROOT,
                   status_code=status.HTTP_200_OK,
                   response_model=UserValidateResponse)
def validate_user(user_payload=Depends(validate_jwt_user_token), db=Depends(get_db)): #auth
    user = db.query(User).filter(User.email == user_payload.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    logger.info("User info retrieved: %s", user_payload.email)
    return UserValidateResponse(
        user_payload=user_payload.model_dump()
    )




#user endpoint for deletion
@user_router.delete(Endpoints.ROOT,
                     status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_payload=Depends(validate_jwt_user_token), db=Depends(get_db)):
    user = db.query(User).filter(User.email == user_payload.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    try:
        db.delete(user)
        db.commit()
    except Exception as e:
        db.rollback()
       # logger.error(f"Error deleting user: {e}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error.")
    logger.info("Useer deleted: %s", user_payload.email)
    return {"message": "User deleted successfully."}


#user endpoint for updating user information
@user_router.patch(Endpoints.ROOT,
                     status_code=status.HTTP_204_NO_CONTENT)
def update_user(user_update_data : UserUpdateData, user_payload=Depends(validate_jwt_user_token), db=Depends(get_db)):
    user = db.query(User).filter(User.email == user_payload.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    try:
        #we want to update whatever the user requested, if no change go to next change

        if user_update_data.address:

            user.address= user_update_data.address

        if user_update_data.password:
            new_password_hashed= hash_password(user_update_data.password)
            user.hashed_password = new_password_hashed

        db.commit()

    except Exception as e:
        #user changes that are not allowed are caught here and returns DB error
        db.rollback()

        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Interanl Server Error.")

    logger.info("Useer updated: %s", user_payload.email)
    return {"message": "User updated successfully."}



#user endpoint for retrieving user information
@user_router.get(Endpoints.ROOT,
                   status_code=status.HTTP_201_CREATED,
                   response_model=UserVoteResponse)
def get_user(user_payload=Depends(validate_jwt_user_token), db=Depends(get_db)):
    #check if user exist
    user = db.query(User).filter(User.email == user_payload.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")

    vote = db.query(Votes).filter(Votes.user_id == user.user_id).first()
    # if user has no vote try
    if not vote:

        try:  # add new vote
            new_vote = Votes(
                user_id=user.user_id,
                candidate_id=user_vote_data.candidate_id
            )
            db.add(new_vote)
            db.commit()
        except Exception as e:
            db.rollback()
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error.")

        db.refresh(new_vote)
        logger.info("Vote registered: %s", user_vote_data.candidate_id)
        return UserVoteResponse(
            vote_id=new_vote.vote_id,
            candidate_id=user_vote_data.candidate_id

        )
    else:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User has already voted.")


