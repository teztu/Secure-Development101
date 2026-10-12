from fastapi import APIRouter, status, Depends, HTTPException
from utils.security import validate_jwt_user_token, validate_jwt_token
from utils.constants import Endpoints
from src.bank_account.accountSchema import AccountRegResponse, AccountDepositData, AccountDepositResponse
from utils.db_model import User, Account
from utils.db import get_db

from loggercfg import get_logger
logger = get_logger()

bankaccount_router = APIRouter(prefix=Endpoints.ACCOUNT, tags=["account"])



# Registration endpoint
@bankaccount_router.post(Endpoints.ROOT,
                   status_code=status.HTTP_201_CREATED,
                   response_model=AccountRegResponse)
def register_account(user_payload=Depends(validate_jwt_user_token),db=Depends(get_db)):
    #search for user in db
    user = db.query(User).filter(User.email == user_payload.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")


    try:
        new_account = Account(user_id=user.user_id)
        db.add(new_account)
        db.commit()
    except Exception as e:
        db.rollback()
        #print(f"Error registering account: {e}")
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error.")

    db.refresh(new_account)
    print(new_account)
    logger.info("New account registered: %s", user.user_id)
    return AccountRegResponse(
        account=new_account.account_id,

    )
