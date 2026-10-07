from enum import unique
from gc import collect

from utils.db import Base, Engine
from sqlalchemy import Column, Integer, String, TIMESTAMP, func, ForeignKey
from utils.constants import Tables, Columns, ForeignKeys
from sqlalchemy.sql import func



class Admin(Base):
    __tablename__ = Tables.ADMIN

    admin_id = Column(Columns.ADMIN_ID, Integer, primary_key=True, index=True)
    email = Column(Columns.EMAIL, String, unique=True, index=True, nullable=False)
    name = Column(Columns.NAME, String, nullable=False)
    hashed_password = Column(Columns.HASHED_PASSWORD, String, nullable=False)
    created_at = Column(Columns.CREATED_AT, TIMESTAMP(timezone=True), nullable=False, server_default=func.now())
    updated_at = Column(Columns.UPDATED_AT, TIMESTAMP(timezone=True), nullable=False, server_default=func.now())
    deleted_at = Column(Columns.DELETED_AT, TIMESTAMP(timezone=True), nullable=True, server_default=None)
    note = Column(Columns.NOTE, String, nullable=True)
    mfa_hash=Column(Columns.MFA_HASH, String, nullable=True)
    mfa_expiry=Column(Columns.MFA_EXPIRY, TIMESTAMP(timezone=True), nullable=True, )
    mfa_attempts=Column(Columns.MFA_ATTEMPTS, Integer, nullable=False, default=0)

class User(Base):
    __tablename__=Tables.USER
    user_id= Column(Columns.USER_ID, Integer, primary_key=True, index=True)
    email = Column(Columns.EMAIL, String, unique=True, index=True, nullable=False)
    name= Column(Columns.NAME, String, nullable=False)
    hashed_password= Column(Columns.HASHED_PASSWORD,String, nullable=False)
    created_at = Column(Columns.CREATED_AT, TIMESTAMP(timezone=True), nullable=False, server_default=func.now())
    updated_at = Column(Columns.UPDATED_AT, TIMESTAMP(timezone=True), nullable=False, server_default=func.now())
    deleted_at = Column(Columns.DELETED_AT, TIMESTAMP(timezone=True), nullable=True, server_default=None)
    note = Column(Columns.NOTE, String, nullable=True)

class Candidate(Base):
    __tablename__ = Tables.CANDIDATE

    candidate_id=Column(Columns.CANDIDATE_ID, Integer, primary_key=True, unique=True, index=True)
    candidate_name=Column(Columns.NAME, String, nullable=False)
    candidate_email = Column(Columns.EMAIL, String, unique=True, index=True, nullable=False)

    #relationship
    admin_id = Column(Integer, ForeignKey(ForeignKeys.CANDIDATE_ADMIN, ondelete="SET NULL"), nullable=True)


class Votes(Base):
    __tablename__= Tables.VOTES
    vote_id=Column(Columns.VOTE_ID, Integer, index=True, nullable=False, primary_key=True)
    user_id = Column(Columns.USER_ID, Integer, unique=True, nullable=False)
    # relationship
    candidate_id = Column(Integer, ForeignKey(ForeignKeys.CANDIDATE_ID), nullable=False)


if __name__ == "__main__":
    Base.metadata.create_all(bind=Engine)