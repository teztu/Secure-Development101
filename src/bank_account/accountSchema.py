from pydantic import BaseModel, Field
from decimal import Decimal






class AccountRegResponse(BaseModel):
    account_id: int




class AccountDepositData(BaseModel):
    deposit_amount: Decimal = Field(max_digits=12, decimal_places=2, gt=0)

class AccountDepositResponse(BaseModel):
    message: str = "deposit success"
    account_id: int
    new_balance : Decimal

class AccountResponse(BaseModel):
    account_id: int


class AccountData(BaseModel):
    account_id: int
    current_balance: Decimal