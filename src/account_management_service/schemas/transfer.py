from pydantic import BaseModel, Field
from datetime import datetime
from decimal import Decimal
import uuid

def generate_idempotency_key() -> str:
    """Generate a unique idempotency key"""
    return str(uuid.uuid4())

class TransferRequest(BaseModel):
    from_account_id: int = Field(..., ge=1)
    to_account_id: int = Field(..., ge=1)
    amount: Decimal = Field(..., gt=0)
    idempotency_key: str | None = Field(default_factory=generate_idempotency_key, description="Unique key to prevent duplicate transfers")

class TransferResponse(BaseModel):
    id: int
    from_account_id: int
    to_account_id: int
    amount: Decimal
    timestamp: datetime

    class Config:
        from_attributes = True