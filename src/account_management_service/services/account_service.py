from sqlalchemy.orm import Session
from account_management_service.repositories.account_repo import AccountRepository
from account_management_service.models.account import Account
from decimal import Decimal
from account_management_service.core.logging import get_logger
from account_management_service.core.exceptions import DomainError

log = get_logger("service.account_service")


class AccountService:
    
    def __init__(self, db: Session):
        self.db = db
        self.repository = AccountRepository(db)
    
    def create_account(self, customer_id: int, initial_balance: Decimal) -> Account:
        if initial_balance < 0:
            log.warning("account.service.create_account.invalid_initial_balance")
            raise DomainError("Initial balance cannot be negative", "INVALID_INITIAL_BALANCE")
        if initial_balance < Decimal("500.00"):
            log.warning("account.service.create_account.invalid_initial_balance")
            raise DomainError("Initial balance cannot be less than 500.00", "INVALID_INITIAL_BALANCE")
        
        return self.repository.create(customer_id, initial_balance)
    
    def get_account(self, account_id: int) -> Account:
        account = self.repository.get_by_id(account_id)
        if not account:
            log.warning("account.service.get_account.account_not_found", account_id=account_id)
            raise DomainError(f"Account with ID {account_id} not found", "ACCOUNT_NOT_FOUND")
        return account
    
    def get_balance(self, account_id: int) -> Decimal:
        account = self.get_account(account_id)
        return account.balance

    def deposit(self, account_id: int, amount: Decimal) -> Decimal:
       if amount <=0:
           log.warning("account.service.deposit.invalid_amount")
           raise DomainError("Deposit amount must be greater than zero", "INVALID_AMOUNT")
        
       account = self.get_account(account_id)
       new_balance = account.balance + amount
       self.repository.update_balance(account, new_balance)
       return new_balance