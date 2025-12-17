from sqlalchemy.orm import Session
from account_management_service.models.transfer import Transfer
from decimal import Decimal
from account_management_service.core.logging import get_logger

log = get_logger("repositories.transfer_repo")

class TransferRepository:
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, from_id: str, to_id: str, amount: Decimal) -> Transfer:
        log.debug("transfer.repo.create.started")
        transfer = Transfer(from_account_id=from_id, to_account_id=to_id, amount=amount)
        self.db.add(transfer)
        self.db.flush()
        self.db.refresh(transfer)
        log.debug("transfer.repo.create.completed", transfer_id=transfer.id)
        return transfer
    
    def get_history(self, account_id: int):
        log.debug("transfer.repo.get_history.started", account_id=account_id)
        transfers = (self.db.query(Transfer) 
                .filter( (Transfer.from_account_id == account_id) |
                        (Transfer.to_account_id == account_id))
                .order_by(Transfer.timestamp.desc())
                .all())
        log.debug("transfer.repo.get_history.completed", transfers=transfers)
        return transfers
