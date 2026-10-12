from enum import unique
from gc import collect

from utils.db import Base, Engine
from sqlalchemy import Column, Integer, String, TIMESTAMP, func, ForeignKey, Numeric
from utils.constants import Tables, Columns, ForeignKeys
from sqlalchemy.sql import func





class User(Base):
    __tablename__=Tables.USER
    user_id= Column(Columns.USER_ID, Integer, primary_key=True, index=True)
    email = Column(Columns.EMAIL, String, unique=True, index=True, nullable=False)
    address = Column(Columns.ADDRESS, String, nullable=False)
    name= Column(Columns.NAME, String, nullable=False)
    hashed_password= Column(Columns.HASHED_PASSWORD,String, nullable=False)
    created_at = Column(Columns.CREATED_AT, TIMESTAMP(timezone=True), nullable=False, server_default=func.now())
    updated_at = Column(Columns.UPDATED_AT, TIMESTAMP(timezone=True), nullable=False, server_default=func.now())
    deleted_at = Column(Columns.DELETED_AT, TIMESTAMP(timezone=True), nullable=True, server_default=None)
    #note = Column(Columns.NOTE, String, nullable=True)
    token_version = Column(Columns.TOKEN_VERSION, Integer, nullable=False, default=0, server_default="0",)

#eksmeple på FK
##relationship
# #admin_id = Column(Integer, ForeignKey(ForeignKeys.CANDIDATE_ADMIN, ondelete="SET NULL"), nullable=True)
class Account(Base):
    __tablename__=Tables.ACCOUNT

    account_id= Column(Columns.ACCOUNT_ID, Integer, primary_key=True, index=True)
    balance= Column(Columns.ACCOUNT_BALANCE, Numeric(12,2) ,nullable=False, default=0, server_default="0")
    #note = Column(Columns.NOTE, String, nullable=True)
    user_id = Column(Columns.USER_ID, Integer,ForeignKey(ForeignKeys.ACCOUNT_USER, ondelete="CASCADE"),nullable=False)

class Transfer(Base):
    __tablename__=Tables.TRANSFER
    transfer_id = Column(Columns.TRANSFER_ID, Integer, primary_key=True, index=True)
    encrypted_note = Column(Columns.ENCRYPTED_NOTE, String, nullable=False)
    transfer_amount = Column(Columns.TRANSFER_AMOUNT, Numeric(12,2) ,nullable=False, default=0, server_default="0")
    created_at = Column(Columns.CREATED_AT, TIMESTAMP(timezone=True), nullable=False, server_default=func.now())
    RECIPIENT_ACCOUNT_ID = Column(Columns.RECIPIENT_ACCOUNT_ID, Integer,ForeignKey(ForeignKeys.TRANSFER_ACCOUNT, ondelete="SET NULL"),nullable=True)
    SENDER_ACCOUNT_ID = Column(Columns.SENDER_ACCOUNT_ID, Integer,ForeignKey(ForeignKeys.TRANSFER_ACCOUNT, ondelete="SET NULL"), nullable=True)





if __name__ == "__main__":
    Base.metadata.create_all(bind=Engine)