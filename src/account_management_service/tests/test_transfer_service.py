import pytest
from account_management_service.services.transfer_service import TransferService
from account_management_service.core.exceptions import DomainError
from decimal import Decimal

class TestTransferService:
    """Test suite for TransferService"""

    def test_transfer_money_invalid_amount(self, db_session, sample_account):
        """Test transferring money with invalid amount"""
        service = TransferService(db_session)
        with pytest.raises(DomainError, match="Transfer amount must be greater than zero"):
            service.transfer_money(sample_account.id, sample_account.id, Decimal("-100.00"))

    def test_transfer_money_source_account_not_found(self, db_session, sample_account):
        """Test transferring money with source account not found"""
        service = TransferService(db_session)
        with pytest.raises(DomainError, match="Source account .* not found"):
            service.transfer_money(99999, sample_account.id, Decimal("100.00"))

    def test_transfer_money_destination_account_not_found(self, db_session, sample_account):
        """Test transferring money with destination account not found"""
        service = TransferService(db_session)
        with pytest.raises(DomainError, match="Destination account .* not found"):
            service.transfer_money(sample_account.id, 99999, Decimal("100.00"))