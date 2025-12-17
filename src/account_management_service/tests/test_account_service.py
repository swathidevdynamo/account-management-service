import pytest
from account_management_service.services.account_service import AccountService
from account_management_service.core.exceptions import DomainError
from decimal import Decimal

class TestAccountService:
    """Test suite for AccountService"""

    def test_create_account_with_positive_balance(self, db_session, sample_customer):
        """Test creating an account with positive balance"""
        service = AccountService(db_session)
        account = service.create_account(sample_customer.id, Decimal("1000.00"))
        
        assert account.id is not None
        assert account.customer_id == sample_customer.id
        assert account.balance == Decimal("1000.00")

    def test_create_account_with_negative_balance_raises_error(self, db_session, sample_customer):
        """Test that creating account with negative balance raises DomainError"""
        service = AccountService(db_session)
        
        with pytest.raises(DomainError, match="Initial balance cannot be negative"):
            service.create_account(sample_customer.id, Decimal("-100.00"))

    def test_create_account_with_less_than_min_balance_raises_error(self, db_session, sample_customer):
        """Test that creating account with less than min balance raises DomainError"""

        service = AccountService(db_session)

        with pytest.raises(DomainError, match="Initial balance cannot be less than 500.00"):
            service.create_account(sample_customer.id, Decimal("499.99"))

    def test_get_account_success(self, db_session, sample_account):
        """Test retrieving an existing account"""
        service = AccountService(db_session)
        account = service.get_account(sample_account.id)
        
        assert account.id == sample_account.id
        assert account.balance == Decimal("1000.00")

    def test_get_account_not_found(self, db_session):
        """Test that getting non-existent account raises DomainError"""
        service = AccountService(db_session)
        
        with pytest.raises(DomainError, match="Account with ID .* not found"):
            service.get_account(99999)  # Non-existent integer ID

    def test_get_balance_success(self, db_session, sample_account):
        """Test getting account balance"""
        service = AccountService(db_session)
        balance = service.get_balance(sample_account.id)
        
        assert balance == Decimal("1000.00")


