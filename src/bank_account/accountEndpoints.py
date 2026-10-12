from fastapi import APIRouter, status, Depends, HTTPException
from utils.security import validate_jwt_user_token
from utils.constants import Endpoints
from src.bank_account.accountSchema import AccountRegResponse, AccountDepositData, AccountDepositResponse, \
    AccountResponse, AccountData
from utils.db_model import User, Account
from utils.db import get_db
from config import Settings
from loggercfg import get_logger


logger = get_logger()
settings = Settings()
bankaccount_router = APIRouter(prefix=Endpoints.ACCOUNT, tags=["account"])



# Registration endpoint
@bankaccount_router.post(Endpoints.ROOT,
                   status_code=status.HTTP_201_CREATED,
                   response_model=AccountRegResponse)
def register_account(user_payload=Depends(validate_jwt_user_token),db=Depends(get_db)):
    """
       Endpoint for registering a new bank account
       """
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

    logger.info("New account registered: %s", user.user_id)
    return AccountRegResponse(
        account_id=new_account.account_id,

    )

@bankaccount_router.get(
    Endpoints.ROOT,
    status_code=status.HTTP_200_OK,
    response_model=list[AccountResponse],
)
def get_all_accounts(user_payload=Depends(validate_jwt_user_token),
                     db=Depends(get_db)):
    """
    Endpoint for showing all accounts belonging to the user
    """
    user = db.query(User).filter(User.email == user_payload.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    accounts = db.query(Account).filter(Account.user_id == user.user_id).all()
    all_accounts = []

    for account in accounts:

            response = AccountResponse(
                account_id=account.account_id,
                balance=account.balance)
            all_accounts.append(response)

    logger.info("Accounts for %s retrieved", user_payload.email)
    return all_accounts


#account endpoint for retrieving account information by id
@bankaccount_router.get(Endpoints.ACCOUNT_ID,
                   status_code=status.HTTP_200_OK,
                   response_model=AccountData)
def get_account(account_id: int, user_payload=Depends(validate_jwt_user_token), db=Depends(get_db)):
    """
    Endpoint for viewing an account based on ID
    """
    #check if user exist
    user = db.query(User).filter(User.email == user_payload.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    #check if user has an account
    account = db.query(Account).filter(
        Account.account_id == account_id,
        Account.user_id == user.user_id).first()
    if not account:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account ID not found.")
    logger.info("Account ID %s retrieved by user %s", account.account_id, user.user_id)
    return AccountData(account_id=account.account_id, current_balance=account.balance)

@bankaccount_router.delete(Endpoints.ACCOUNT_ID,
                     status_code=status.HTTP_204_NO_CONTENT)
def delete_account(account_id: int, user_payload=Depends(validate_jwt_user_token), db=Depends(get_db)):
    """
        Endpoint for deleting an account based on the given ID"
        """
    user = db.query(User).filter(User.email == user_payload.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")

    #verify the account exists, and if the account belongs to the authed user
    # we dont want to delete a random account, so have to make sure it is correct
    account = db.query(Account).filter(Account.account_id == account_id,
                                       Account.user_id == user.user_id).first()
    if not account:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found.")

    #dont want to delete accounts with money in it
    if account.balance != 0:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT,
                            detail="Non empty account cannot be deleted")


    try:
        db.delete(account)
        db.commit()
    except Exception as e:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error.")
    logger.info("Account %s deleted by user %s", account_id, user.user_id)
    return {"message": "Account deleted successfully."}


#account endpoint for updating account information
@bankaccount_router.patch(Endpoints.ACCOUNT_ID,
                     status_code=status.HTTP_200_OK,
                     response_model=AccountDepositResponse)
def update_balance(account_id: int, account_update_data : AccountDepositData, user_payload=Depends(validate_jwt_user_token), db=Depends(get_db)):
    """
   Endpoint to update the account balance
    """
    user = db.query(User).filter(User.email == user_payload.email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")

    # verify the account exists, and if the account belongs to the authed user
    # we dont want to delete a random account, so have to make sure it is correct
    account = db.query(Account).filter(Account.account_id == account_id,
                                           Account.user_id == user.user_id).first()
    if not account:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found.")

    try:
        #we want to update whatever the user requested, if no change go to next change

        if account_update_data.deposit_amount > settings.MAX_DEPOSIT:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Above max deposit limit",
            )
        #if below max deposit we change balance
        account.balance += account_update_data.deposit_amount
        #can add more here for future development

        db.commit()

    except Exception as e:
        #user changes that are not allowed are caught here and returns DB error
        db.rollback()

        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Interanl Server Error.")

    logger.info("Account balance updated: %s", user_payload.email)
    return AccountDepositResponse(
        message="deposit success",
        account_id=account.account_id,
        new_balance=account.balance

    )

