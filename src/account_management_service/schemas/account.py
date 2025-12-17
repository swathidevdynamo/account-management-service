from pydantic import BaseModel, Field, EmailStr
from decimal import Decimal


class CreateAccountRequest(BaseModel):
    name: str
    email: EmailStr
    phone: str
    address: str
    initial_deposit: Decimal = Field(..., ge=Decimal("500.00"), description="Minimum deposit required is $500.00")


class AccountResponse(BaseModel):
    id: int
    name: str
    balance: Decimal

    class Config:
        from_attributes = True

class BalanceResponse(BaseModel):
    account_id: int
    balance: Decimal