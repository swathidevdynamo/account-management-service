
from sqlalchemy.orm import Session
from account_management_service.repositories.transfer_repo import TransferRepository
from account_management_service.repositories.account_repo import AccountRepository
from account_management_service.models.transfer import Transfer
from decimal import Decimal
from account_management_service.core.logging import get_logger
from account_management_service.core.exceptions import DomainError

log = get_logger("services.transfer_service")


class TransferService:
    
    def __init__(self, db: Session):
        self.db = db
        self.transfer_repo = TransferRepository(db)
        self.account_repo = AccountRepository(db)
    
    def transfer_money(self, from_account_id: int, to_account_id: int, amount: Decimal) -> Transfer:
        if amount <= 0:
            log.warning("transfer.service.transfer_money.invalid_amount")
            raise DomainError("Transfer amount must be greater than zero", "INVALID_AMOUNT")
        
        from_acc = self.account_repo.get_by_id(from_account_id)
        if not from_acc:
            log.warning("transfer.service.transfer_money.source_account_not_found", account_id=from_account_id)
            raise DomainError(f"Source account {from_account_id} not found", "SOURCE_ACCOUNT_NOT_FOUND")
        
        to_acc = self.account_repo.get_by_id(to_account_id)
        if not to_acc:
            log.warning("transfer.service.transfer_money.destination_account_not_found", account_id=to_account_id)
            raise DomainError(f"Destination account {to_account_id} not found", "DESTINATION_ACCOUNT_NOT_FOUND")
        
        if from_acc.balance < amount:
            log.warning("transfer.service.transfer_money.insufficient_funds", account_id=from_account_id, amount=amount)
            raise DomainError(f"Insufficient funds. Available: {from_acc.balance}, Requested: {amount}", "INSUFFICIENT_FUNDS")
        
        if from_account_id == to_account_id:
            log.warning("transfer.service.transfer_money.same_account", account_id=from_account_id)
            raise DomainError("Cannot transfer to the same account", "SAME_ACCOUNT")
        
        new_from_balance = from_acc.balance - amount
        new_to_balance = to_acc.balance + amount
        
        self.account_repo.update_balance(from_acc, new_from_balance)
        self.account_repo.update_balance(to_acc, new_to_balance)
        
        transfer = self.transfer_repo.create(from_account_id, to_account_id, amount)
        
        return transfer
    
    def get_transfer_history(self, account_id: int) -> list:
        transfers = self.transfer_repo.get_history(account_id)
        return transfers

