# We will make fastaip router here for users

from fastapi import APIRouter, status, Depends, HTTPException
from utils.security import validate_jwt_user_token, generate_user_jwt
from utils.security import hash_password, verify_and_update_password
from utils.constants import Endpoints
from src.user.userSchema import UserRegData, UserLoginData, UserRegResponse, UserLoginResponse, \
    UserValidateResponse, UserUpdateData, UserInfoResponse, UserUpdateResponse, UserLogOutResponse
from utils.data_types import UserJWTPayload
from utils.db_model import User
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
    """
       Input: Name, address, unique email and password
       Output: HTTP 201 with name, address, email and a success message.
       Description: The method registers a new user and stores
       the password as a hash.
       """
    user = db.query(User).filter(User.email == user_reg_data.email).first()
    if user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="User with this email already exists.")

    try:
        new_user = User(**user_reg_data.model_dump(exclude={"password"}),
                          hashed_password=hash_password(user_reg_data.password))
        db.add(new_user)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error.")
    db.refresh(new_user)
    #print(new_user)
    logger.info("User registered: %s", user_reg_data.email)
    return UserRegResponse(
        name=user_reg_data.name,
        email=user_reg_data.email,
        address= user_reg_data.address
    )

#login user
@user_router.post(Endpoints.LOGIN,
                   status_code=status.HTTP_200_OK,
                   response_model=UserLoginResponse)
def login_user(user_login_data: UserLoginData, db=Depends(get_db)):
    """
    Input: the user email and password
    Output: http200, a jwt token and a success message
    Description: the endpoint verifies the user credentials and then generates a user JWT token.
    """
    # First we verify the email and that the user exists in the database.
    user = db.query(User).filter(User.email == user_login_data.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password.")
    # now time to verify the password
    verified, updated_hash = verify_and_update_password(user_login_data.password, user.hashed_password)

    if not verified:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password.")
    #we dont tell whehter someone managed to guess correct email or password if that would be the case

    # Generating JWT to return to the user
    payload = UserJWTPayload(
        email=user.email,
        token_version=user.token_version,
    )
    jwt_token = generate_user_jwt(payload)
    #logging
    logger.info("Useer logged in: %s", user_login_data.email)
    return UserLoginResponse(
        token=jwt_token
    )

#validaiton
@user_router.get(Endpoints.VALIDATE,
                   status_code=status.HTTP_200_OK,
                   response_model=UserValidateResponse)
def validate_user(user_payload=Depends(validate_jwt_user_token), db=Depends(get_db)): #auth
    """
    Input: valid JWT token from the user payload
    Output: HTTP200, user_payload and a success message.
    Description: Validates the user, and returns a user payload
    """
    user = db.query(User).filter(User.email == user_payload.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    logger.info("User validated: %s", user_payload.email)
    return UserValidateResponse(
        user_payload=user_payload.model_dump()
    )




#user endpoint for deletion
@user_router.delete(Endpoints.ROOT,
                     status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_payload=Depends(validate_jwt_user_token), db=Depends(get_db)):
    """
    Input: valid JWT token from the user payload
    Output: HTTP 204 with no response body.
    Description: Deletes the authenticated user from the database
    """
    user = db.query(User).filter(User.email == user_payload.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    try:
        db.delete(user)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error.")
    logger.info("Useer deleted: %s", user_payload.email)
    return {"message": "User deleted successfully."}


#user endpoint for updating user information
@user_router.patch(Endpoints.ROOT,
                     status_code=status.HTTP_200_OK,
                     response_model=UserUpdateResponse)
def update_user(user_update_data : UserUpdateData, user_payload=Depends(validate_jwt_user_token), db=Depends(get_db)):
    """
    Input: valid jwt token from user payload, address and/or password
       Output: HTTP 200 + succcess message
       Description: Patches(updates) the authenticated user address and/or password
       and hashes password before being stored in db


    """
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
                   status_code=status.HTTP_200_OK,
                   response_model=UserInfoResponse)
def get_user(user_payload=Depends(validate_jwt_user_token), db=Depends(get_db)):
    """
    Input: valid jwt token from user payload
    Output: HTTP 200, name, email, address and a success message.
    Description: Endpoint that returns the users information except for password
    """
    #check if user exist
    user = db.query(User).filter(User.email == user_payload.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")

    else:
        logger.info("User information retrieved: %s", user.user_id)
        return UserInfoResponse(
            name=user.name,
            email=user.email,
            address=user.address
        )



@user_router.post(Endpoints.LOGOUT,
                  status_code=status.HTTP_200_OK,
                  response_model=UserLogOutResponse)
def logout_user(user_payload=Depends(validate_jwt_user_token), db=Depends(get_db)):
    """
    Input: valid jwt token from user payload
    Output: HTTP 200 and logout success message
    Description: a method to handle logouts. Increases the user token_version to invalidate all
    previous JWT tokens for that user
    """
    user = db.query(User).filter(User.email == user_payload.email).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found.")
    #increase token version to invalidate
    try:
        user.token_version += 1
        db.commit()
    except Exception:
        db.rollback()
        raise HTTPException(status_code=500, detail="Internal server error.")

    logger.info("User logged out: %s", user.email)
    return {"message": "User logged out successfully."}