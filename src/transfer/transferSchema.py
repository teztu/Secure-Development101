from pydantic import BaseModel, SecretStr, Field
from decimal import Decimal





class TransferData(BaseModel):
    recipient_id: int
    transfer_amount: Decimal = Field(max_digits=12, decimal_places=2, gt=0)
    note: SecretStr