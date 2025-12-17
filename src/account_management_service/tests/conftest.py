import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from decimal import Decimal
from account_management_service.database.db import Base
from account_management_service.models.customer import Customer
from account_management_service.models.account import Account


# Create in-memory SQLite database for testing
@pytest.fixture(scope="session")
def engine():
    """Create test database engine"""
    engine = create_engine("sqlite:///:memory:")
    Base.metadata.create_all(engine)
    return engine


@pytest.fixture(scope="function")
def db_session(engine):
    """Create a new database session for each test"""
    connection = engine.connect()
    transaction = connection.begin()
    session = sessionmaker(bind=connection)(bind=connection)
    
    yield session
    
    session.close()
    transaction.rollback()
    connection.close()


@pytest.fixture
def sample_customer(db_session):
    """Create a sample customer for testing"""
    customer = Customer(
        name="John Doe",
        email="john@example.com",
        phone="1234567890",
        address="123 Main St"
    )
    db_session.add(customer)
    db_session.commit()
    return customer


@pytest.fixture
def sample_account(db_session, sample_customer):
    """Create a sample account for testing"""
    account = Account(
        customer_id=sample_customer.id,
        balance=Decimal("1000.00")
    )
    db_session.add(account)
    db_session.commit()
    return account


@pytest.fixture
def second_account(db_session, sample_customer):
    """Create a second account for transfer testing"""
    account = Account(
        customer_id=sample_customer.id,
        balance=Decimal("500.00")
    )
    db_session.add(account)
    db_session.commit()
    return account
