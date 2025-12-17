from sqlalchemy.orm import Session
from account_management_service.models.customer import Customer
from account_management_service.core.logging import get_logger

log = get_logger("repository.customer_repo")

class CustomerRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_or_create(self, name: str, email: str, phone: str, address: str) -> Customer:
        """
        Get existing customer or create a new one.
        
        Uses flush() instead of commit() to maintain transaction atomicity.
        The actual commit should be handled at the service layer.
        """
        log.debug("customer.repo.get_or_create.started")
        customer = self.db.query(Customer).filter(
            Customer.name == name, 
            Customer.email == email, 
            Customer.phone == phone, 
            Customer.address == address
        ).first()
        
        if not customer:
            customer = Customer(name=name, email=email, phone=phone, address=address)
            self.db.add(customer)
            # Use flush() to get the ID without committing the transaction
            # This allows the service layer to rollback if account creation fails
            self.db.flush()
            self.db.refresh(customer)
            log.debug("customer.repo.get_or_create.created", customer_id=customer.id)
        else:
            log.debug("customer.repo.get_or_create.found_existing", customer_id=customer.id)
        
        return customer
