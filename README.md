# Account Management Service

A modern, well-structured banking system API built with **FastAPI** and **SQLAlchemy**. This service allows you to manage customer accounts, create transfers, and track transaction history with a clean layered architecture.

## Features

- ✅ **Layered Architecture**: Clean separation of concerns (API → Schemas → Services → Repositories → Models)
- ✅ **Interactive API Documentation**: Built-in Swagger UI at `/docs` and ReDoc at `/redoc`
- ✅ **Type Safety**: Full Python type hints and Pydantic validation
- ✅ **Business Logic**: Comprehensive validation and error handling
- ✅ **Easy Setup**: Modern dependency management with `uv` package manager
- ✅ **Customer Management**: Create and manage customer accounts
- ✅ **Money Transfers**: Secure transfer operations between accounts
- ✅ **Transaction History**: Track all transfers with timestamps

## Tech Stack

- **Framework**: FastAPI 0.123.7+
- **Database**: SQLAlchemy 2.0+ with SQLite (easily switch to PostgreSQL)
- **Data Validation**: Pydantic 2.12+
- **Email Validation**: email-validator 2.1+
- **Server**: Uvicorn 0.38+
- **Package Manager**: uv

## Installation & Setup

### 1. Clone the Repository
```bash
cd account-management-service
```

### 2. Install Dependencies
```bash
uv sync
```

### 3. Run the Application
```bash
uv run start
```

The server will start at `http://localhost:8077`

### 4. Access API Documentation
- **Swagger UI**: `http://localhost:8077/docs`
- **ReDoc**: `http://localhost:8077/redoc`
- **OpenAPI Schema**: `http://localhost:8077/openapi.json`

---

## API Routes

### 1. Create Customer Account
**Endpoint**: `POST /v1/accounts`

Creates a new customer and their first account with an initial balance.

**Request Headers**:
```
Content-Type: application/json
```

**Request Body**:
```json
{
  "name": "Swathi Munnangi",
  "email": "swathi.munnangi@example.com",
  "phone": "1213131313",
  "address": "Karlstrasse 12, Reutlingen",
  "initial_deposit": 500.00
}
```

**Response** (201 Created):
```json
{
  "id": 1,
  "customer_id": 1,
  "balance": 500.00
}
```

**Error Responses**:
- `400 Bad Request`: Invalid input (e.g., negative balance, empty name)
- `422 Unprocessable Entity`: Validation error (e.g., invalid email format)

### 2. Transfer Money
**Endpoint**: `POST /v1/transfers`

Transfer money from one account to another with validation for sufficient funds.

**Request Headers**:
```
Content-Type: application/json
```

**Request Body**:
```json
{
  "from_account_id": 1,
  "to_account_id": 2,
  "amount": 500.00
}
```

**Response** (201 Created):
```json
{
  "id": 1,
  "from_account_id": 1,
  "to_account_id": 2,
  "amount": 50.00,
  "timestamp": "2025-12-07T10:30:45.123456"
}
```

### 3. Get Account Balance
**Endpoint**: `GET /v1/accounts/{account_id}/balance`

Retrieve the current balance of a specific account.

**Path Parameters**:
- `account_id` (integer): The ID of the account

**Response** (200 OK):
```json
{
  "account_id": 1,
  "balance": 450.00
}
```

**Error Responses**:
- `404 Not Found`: Account not found

### 4. Get Transfer History
**Endpoint**: `GET /v1/accounts/{account_id}/transfers`

Retrieve all transfers (sent and received) for a specific account, ordered by most recent first.

**Path Parameters**:
- `account_id` (integer): The ID of the account

**Response** (200 OK):
```json
[
  {
    "id": 1,
    "from_account_id": 1,
    "to_account_id": 2,
    "amount": 500.00,
    "timestamp": "2025-12-07T10:30:45.123456"
  },
  {
    "id": 2,
    "from_account_id": 3,
    "to_account_id": 1,
    "amount": 250.00,
    "timestamp": "2025-12-07T09:15:30.987654"
  }
]
```

**Error Responses**:
- `404 Not Found`: Account not found

### 5. Deposit Money
**END POINT**: `PATCH /v1/accounts/{account_id}/deposit`

deposit money to a specific account

**Path Parameters**:
-`account_id` (integer): The ID of the account

**Query Parameters**:
-`amount` (Number) : The amount to deposit into the account

**Response** (200 OK):
```json
{
  "account_id": 1,
  "balance": "691.0000000000"
}
```

**Error Responses**:
- `404 Not Found`: Account not found

## Error Handling

The API uses standard HTTP status codes and includes detailed error messages:

| Status Code | Description |
|------------|-------------|
| 200 | OK - Request successful |
| 201 | Created - Resource created successfully |
| 400 | Bad Request - Invalid input or business logic violation |
| 404 | Not Found - Resource doesn't exist |
| 422 | Unprocessable Entity - Validation error |
---

## Project Structure

```
account-management-service/
├── src/account_management_service/
│   ├── api/
│   │   └── v1/
│   │       ├── __init__.py
│   │       └── routes.py              # HTTP endpoints
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py                  # Application settings
│   │   ├── exceptions.py              # Custom domain exceptions
│   │   ├── idempotency.py             # Idempotency cache for transfers
│   │   ├── logging.py                 # Structured logging configuration
│   │   └── middleware.py              # Request context middleware
│   ├── database/
│   │   ├── __init__.py
│   │   └── db.py                      # Database configuration
│   ├── models/
│   │   ├── __init__.py
│   │   ├── account.py                 # Account DB model
│   │   ├── customer.py                # Customer DB model
│   │   └── transfer.py                # Transfer DB model
│   ├── repositories/
│   │   ├── __init__.py
│   │   ├── account_repo.py            # Account data access
│   │   ├── customer_repo.py           # Customer data access
│   │   └── transfer_repo.py           # Transfer data access
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── account.py                 # Account request/response schemas
│   │   └── transfer.py                # Transfer request/response schemas
│   ├── services/
│   │   ├── __init__.py
│   │   ├── account_service.py         # Account business logic
│   │   ├── banking_service.py         # Orchestrator service (ACID transactions)
│   │   ├── customer_service.py        # Customer business logic
│   │   └── transfer_service.py        # Transfer business logic
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── conftest.py                # Pytest fixtures
│   │   ├── test_account_service.py    # Account service tests
│   │   └── test_customer_service.py   # Customer service tests
│   └── main.py                        # Application entry point
├── logs/                              # Log files (daily rotation)
├── Dockerfile                         # Docker containerization
├── pyproject.toml                     # Project configuration & dependencies
├── uv.lock                            # Dependency lock file
└── README.md                          # This file
```

---

## Development

### Run Tests (when implemented)
```bash
uv run pytest
```

### Run Linting
```bash
uv run ruff check .
```


## Database

The application uses **SQLite** by default (stored as `account_management.db`).


## Performance Notes

- Transfers are validated for sufficient funds before execution
- Transfer history is indexed by account_id and ordered by timestamp
- Database uses foreign keys to maintain referential integrity

---

## creation of accounts, transfer transactions are ACID compliant. 
## Idempotency implemented for "trasfers" using in-memory cache not to perform concurrent transactions. 
## Idempotent key is normally set as UUID from clients directly.

### Architecture flow
 
Clients (Web/Mobile) ------------> LoadBalancer --------> account-management-service (Routes -> Schemas -> Service -> Repositories -> Models)
              


