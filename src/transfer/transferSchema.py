from pydantic import BaseModel, SecretStr, Field
from decimal import Decimal





class TransferData(BaseModel):
    recipient_account_id: int
    sender_account_id: int
    transfer_amount: Decimal = Field(max_digits=12, decimal_places=2, gt=0)
    secretnote: SecretStr


class TransferResponse(BaseModel):
    message: str = "Transfer success"
    transfer_id: int
    sender_account_id: int
    recipient_account_id: int
    transfer_amount: Decimal
    note: str
    sender_new_balance: Decimal