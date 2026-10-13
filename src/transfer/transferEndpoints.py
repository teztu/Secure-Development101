# We will make fastaip router here for transfer

from fastapi import APIRouter, status, Depends, HTTPException
from utils.security import validate_jwt_user_token
from utils.constants import Endpoints
from utils.security import encrypt_note, decrypt_note
from src.transfer.transferSchema import TransferData, TransferResponse
from utils.db_model import User, Account, Transfer
from utils.db import get_db
from loggercfg import get_logger
logger= get_logger()

transfer_router = APIRouter(prefix=Endpoints.TRANSFER, tags=["transfer"])




@transfer_router.post(Endpoints.ROOT, #/post
                   status_code=status.HTTP_201_CREATED,
                   response_model=TransferResponse)
def transfer_money(transfer_data : TransferData ,user_payload=Depends(validate_jwt_user_token), db=Depends(get_db)):
    """
    Input: A valid user JWT token, sender_account_id,
    recipient_account_id, transfer_amount and a note in json body( that gets encrypted and stored in DB).
    Output: HTTP 201 with transfer_id, sender_account_id,
    recipient_account_id, transfer_amount, decrypted note,
    sender_new_balance and a success message.
    Description: Endpoint for a money transfer between two accounts. The one transfering money must be authenticated, have enough capital.
    The recipent account must exist. A note is also transferred, which is encrypted using a FERNET key
    """
    #authentication required
    user = db.query(User).filter(User.email == user_payload.email).first()


    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    #does the user have an account?
    sender = db.query(Account).filter(Account.account_id == transfer_data.sender_account_id,
                                      Account.user_id == user.user_id).first()
    if not sender:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found.")
    #does the recipient have an account
    recipient = db.query(Account).filter(Account.account_id == transfer_data.recipient_account_id).first()
    if not recipient:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Account not found.")
    #check if user has enough money to send desired amount
    if sender.balance < transfer_data.transfer_amount:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Low balance.")

    try:
        #adjust balance
        sender.balance -= transfer_data.transfer_amount
        recipient.balance += transfer_data.transfer_amount
        new_transfer = Transfer(
            sender_account_id=sender.account_id,
            recipient_account_id=recipient.account_id,
            transfer_amount=transfer_data.transfer_amount,
            encrypted_note=encrypt_note(transfer_data.note)
        )
        db.add(new_transfer)
        db.commit()
    except Exception as e:
        db.rollback()
        logger.error("Error transferring from account %s: %s", sender.account_id, e)
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Internal server error.")

    db.refresh(new_transfer)
    logger.info("Transfer %s from account %s to account %s",
                new_transfer.transfer_id, sender.account_id, recipient.account_id)
    return TransferResponse(
        transfer_id=new_transfer.transfer_id,
        sender_account_id=new_transfer.sender_account_id,
        recipient_account_id=new_transfer.recipient_account_id,
        transfer_amount=new_transfer.transfer_amount,
        note=decrypt_note(new_transfer.encrypted_note),
        sender_new_balance=sender.balance
    )


