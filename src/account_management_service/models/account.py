from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship
from decimal import Decimal
from account_management_service.database.db import Base


class Account(Base):
    __tablename__ = "accounts"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    customer_id: Mapped[int] = mapped_column(ForeignKey("customers.id"))
    balance: Mapped[Decimal] = mapped_column(default=Decimal("0.00"))

    customer = relationship("Customer", back_populates="accounts")