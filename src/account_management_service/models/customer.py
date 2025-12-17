from sqlalchemy import VARCHAR, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from account_management_service.database.db import Base


class Customer(Base):
    __tablename__ = "customers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), index=True)
    email: Mapped[str] = mapped_column(VARCHAR(100), index=True)
    phone: Mapped[str] = mapped_column(VARCHAR(20))
    address: Mapped[str] = mapped_column(String(255))

    accounts = relationship("Account", back_populates="customer", cascade="all, delete-orphan")