
from account_management_service.core.exceptions import DomainError
from sqlalchemy.orm import Session
from account_management_service.repositories.customer_repo import CustomerRepository
from account_management_service.models.customer import Customer
from account_management_service.core.logging import get_logger


log = get_logger("service.customer_service")



class CustomerService:
    
    def __init__(self, db: Session):
        self.db = db
        self.repository = CustomerRepository(db)
    
    def get_or_create_customer(self, name: str, email: str, phone: str, address: str) -> Customer:
        if not name or len(name.strip()) == 0:
            log.warning("customer.create.invalid_name")
            raise DomainError("Customer name cannot be empty","INVALID_NAME")
        
        if not email or "@" not in email:
            log.warning("customer.create.invalid_email")
            raise DomainError("Invalid email format", "INVALID_EMAIL")
        
        if not phone or len(phone) < 10:
            log.warning("customer.create.invalid_phone")
            raise DomainError("Invalid phone number","INVALID_PHONE")
        
        if not address or len(address.strip()) == 0:
            log.warning("customer.create.invalid_address")
            raise DomainError("Customer address cannot be empty", "INVALID_ADDRESS")

        customer = self.repository.get_or_create(name, email, phone, address)
        return customer

