
from sqlalchemy.orm import Session
from sqlalchemy.exc import SQLAlchemyError, IntegrityError
from account_management_service.services.customer_service import CustomerService
from account_management_service.services.account_service import AccountService
from account_management_service.services.transfer_service import TransferService
from account_management_service.schemas.account import CreateAccountRequest
from account_management_service.core.exceptions import DomainError
from account_management_service.core.logging import get_logger
from decimal import Decimal


log = get_logger("service.banking_service")


class BankingService:
    def __init__(self, db: Session):
        self.db = db
        self.customer_service = CustomerService(db)
        self.account_service = AccountService(db)
        self.transfer_service = TransferService(db)

    def create_customer_account(self, customer_details: CreateAccountRequest, initial_deposit: Decimal):
        """
        Create a customer and account atomically (ACID compliant).
        
        ACID Properties:
        - Atomicity: Either both customer and account are created, or neither is
        - Consistency: Database constraints are maintained (e.g., foreign keys, not null)
        - Isolation: Concurrent transactions don't interfere with each other
        - Durability: Once committed, changes persist even after system failure
        
        Transaction Flow:
        1. Validate customer details (business rules)
        2. Get or create customer (flush to get ID, don't commit yet)
        3. Create account with initial deposit (flush, don't commit yet)
        4. If all succeeds: commit the entire transaction
        5. If any step fails: rollback everything (customer + account)
        
        Returns:
            tuple: (account, customer_name)
        
        Raises:
            ValueError: If validation fails or database operation fails
            SQLAlchemyError: If database integrity constraint is violated
        """        
        try:
            # Step 1: Get or create customer (uses flush, not commit)
            customer = self.customer_service.get_or_create_customer(
                name=customer_details.name,
                email=customer_details.email,
                phone=customer_details.phone,
                address=customer_details.address
            )
            
            # Step 2: Create account (uses flush, not commit)
            account = self.account_service.create_account(customer.id, initial_deposit)
            
            # Step 3: Commit the entire transaction atomically
            # If this fails, everything above is rolled back automatically
            self.db.commit()
            
            return account, customer.name
            
        except ValueError as e:
            # Business logic validation errors - rollback and re-raise
            self.db.rollback()
            log.warning("banking.create_customer_account.validation_failed",
                     error=str(e))
            raise DomainError(f"Validation error: {str(e)}", "VALIDATION_ERROR")
            
        except IntegrityError as e:
            # Database constraint violations (e.g., duplicate email, foreign key)
            self.db.rollback()
            log.warning("banking.create_customer_account.integrity_error",
                     error=str(e))
            raise DomainError(f"Database constraint violation: {str(e)}", "INTEGRITY_ERROR")
            
        except SQLAlchemyError as e:
            # Any other database errors
            self.db.rollback()
            log.warning("banking.create_customer_account.database_error",
                     error=str(e))
            raise DomainError(f"Database operation failed: {str(e)}", "DATABASE_ERROR")
            
        except Exception as e:
            # Catch-all for unexpected errors
            self.db.rollback()
            log.warning("banking.create_customer_account.unexpected_error",
                     error=str(e), error_type=type(e).__name__)
            raise DomainError(f"Unexpected error creating customer account: {str(e)}", "UNEXPECTED_ERROR")
    
    def transfer(self, from_id: int, to_id: int, amount: Decimal):
        """
        Transfer money between accounts atomically.
        
        If any step fails, all balance updates are rolled back.
        """
        try:
            transfer = self.transfer_service.transfer_money(from_id, to_id, amount)
            self.db.commit()
            return transfer
        except Exception as e:
            log.warning("banking.transfer.error", error=e)
            self.db.rollback()
            raise e
    
    def get_balance(self, account_id: int):
        balance = self.account_service.get_balance(account_id)
        return balance
    
    def get_history(self, account_id: int):
        history = self.transfer_service.get_transfer_history(account_id)
        return history

    def deposit(self, account_id: int, amount:Decimal):
        try:
            balance = self.account_service.deposit(account_id, amount)
            self.db.commit()
            return balance
        except Exception as e:
            self.db.rollback()
            log.warning("banking.deposit.error", error=e)
            raise e