from decimal import Decimal
from sqlalchemy.orm import Session
from account_management_service.models.account import Account
from account_management_service.core.logging import get_logger


log = get_logger("repository.account_repo")

class AccountRepository:
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, customer_id: int, balance: Decimal) -> Account:
        # Ensure balance is always a Decimal, not a float
        log.debug("account.repo.create.started")
        if not isinstance(balance, Decimal):
            balance = Decimal(balance)
        account = Account(customer_id=customer_id, balance=balance)
        self.db.add(account)
        self.db.flush()
        log.debug("account.repo.create.completed", account_id=account.id)
        return account

    def get_by_id(self, account_id: int) -> Account:
        log.debug("account.repo.get_by_id.started", account_id=account_id)
        account = self.db.get(Account, account_id)
        if account:
            log.debug("account.repo.get_by_id.completed", account_id=account.id)
        else:
            log.debug("account.repo.get_by_id.not_found", account_id=account_id)
        return account

    def update_balance(self, account: Account, new_balance: Decimal):
        # Ensure balance is always a Decimal, not a float
        log.debug("account.repo.update_balance.started", account_id=account.id, new_balance=new_balance)
        if not isinstance(new_balance, Decimal):
            log.debug("account.repo.update_balance.invalid_new_balance", new_balance=new_balance, type=type(new_balance))
            new_balance = Decimal(str(new_balance))
        account.balance = new_balance
        self.db.flush()
        log.debug("account.repo.update_balance.completed", account_id=account.id)
        return account