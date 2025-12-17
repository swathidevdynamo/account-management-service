import pytest
from account_management_service.services.customer_service import CustomerService
from account_management_service.core.exceptions import DomainError


class TestCustomerService:
    """Test suite for CustomerService"""

    def test_get_or_create_customer_creates_new(self, db_session):
        """Test creating a new customer"""
        service = CustomerService(db_session)
        customer = service.get_or_create_customer(
            name="Alice Smith",
            email="alice@example.com",
            phone="1234567890",
            address="123 Main St"
        )
        
        assert customer.id is not None
        assert customer.name == "Alice Smith"

    def test_create_customer_empty_name(self, db_session):
        """Test that empty name raises DomainError"""
        service = CustomerService(db_session)
        
        with pytest.raises(DomainError, match="Customer name cannot be empty"):
            service.get_or_create_customer(
                name="",
                email="test@example.com",
                phone="1234567890",
                address="123 Main St"
            )

    def test_create_customer_invalid_email(self, db_session):
        """Test that invalid email raises DomainError"""
        service = CustomerService(db_session)
        
        with pytest.raises(DomainError, match="Invalid email format"):
            service.get_or_create_customer(
                name="John Doe",
                email="invalid-email",
                phone="1234567890",
                address="123 Main St"
            )

    def test_create_customer_short_phone(self, db_session):
        """Test that short phone number raises DomainError"""
        service = CustomerService(db_session)
        
        with pytest.raises(DomainError, match="Invalid phone number"):
            service.get_or_create_customer(
                name="John Doe",
                email="john@example.com",
                phone="123",
                address="123 Main St"
            )

