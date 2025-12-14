# Account Management Service

A modern, well-structured banking system API built with **FastAPI** and **SQLAlchemy**. This service allows you to manage customer accounts, create transfers, and track transaction history with a clean layered architecture.

## Features

- ✅ **Layered Architecture**: Clean separation of concerns (API → Service → Repository → Database)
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

The server will start at `http://localhost:8000`

### 4. Access API Documentation
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`
- **OpenAPI Schema**: `http://localhost:8000/openapi.json`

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
  "address": "Karlstrasse 23, Reutlingen",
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

**Example with cURL**:
```bash
curl -X POST "http://localhost:8000/v1/accounts" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Swathi Munnangi",
    "email": "swathi.munnangi61@gmail.com",
    "phone": "17072226011",
    "address": "Karlstrasse 23, Reutlingen",
    "initial_deposit": 500.00
  }'
```

**Example with Python requests**:
```python
import requests

response = requests.post(
    "http://localhost:8000/v1/accounts",
    json={
        "name": "Swathi Munnangi",
        "email": "swathi.munnangi61@gmail.com",
        "phone": "17072226011",
        "address": "Karlstrasse 23, Reutlingen",
        "initial_deposit": 500.00
    }
)
print(response.json())
```

---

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
  "amount": 500.00,
  "timestamp": "2025-12-07T10:30:45.123456"
}
```

**Error Responses**:
- `400 Bad Request`: 
  - "Transfer amount must be greater than zero"
  - "Source account {account_id} not found"
  - "Destination account {account_id} not found"
  - "Insufficient funds. Available: {balance}, Requested: {amount}"
  - "Cannot transfer to the same account"
- `404 Not Found`: Account doesn't exist

**Example with cURL**:
```bash
curl -X POST "http://localhost:8000/v1/transfers" \
  -H "Content-Type: application/json" \
  -d '{
    "from_account_id": 1,
    "to_account_id": 2,
    "amount": 500.00
  }'
```

**Example with Python requests**:
```python
import requests

response = requests.post(
    "http://localhost:8000/v1/transfers",
    json={
        "from_account_id": 1,
        "to_account_id": 2,
        "amount": 500.00
    }
)
print(response.json())
```

---

### 3. Get Account Balance
**Endpoint**: `GET /v1/accounts/{account_id}/balance`

Retrieve the current balance of a specific account.

**Path Parameters**:
- `account_id` (integer): The ID of the account

**Response** (200 OK):
```json
{
  "account_id": 1,
  "balance": 4500.00
}
```

**Error Responses**:
- `404 Not Found`: Account not found

**Example with cURL**:
```bash
curl -X GET "http://localhost:8000/v1/accounts/1/balance"
```

**Example with Python requests**:
```python
import requests

response = requests.get("http://localhost:8000/v1/accounts/1/balance")
print(response.json())
```

---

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

**Example with cURL**:
```bash
curl -X GET "http://localhost:8000/v1/accounts/1/transfers"
```

**Example with Python requests**:
```python
import requests

response = requests.get("http://localhost:8000/v1/accounts/1/transfers")
print(response.json())
```

---

## Complete Workflow Example

Here's a complete example showing how to use the API:

### Step 1: Create First Account
```bash
curl -X POST "http://localhost:8000/v1/accounts" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Alice Smith",
    "email": "alice@example.com",
    "phone": "1234567890",
    "address": "123 Main St",
    "initial_deposit": 1000.00
  }'
```

### Step 2: Create Second Account
```bash
curl -X POST "http://localhost:8000/v1/accounts" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Bob Johnson",
    "email": "bob@example.com",
    "phone": "0987654321",
    "address": "456 Oak Ave",
    "initial_deposit": 2000.00
  }'
```

### Step 3: Transfer Money
```bash
curl -X POST "http://localhost:8000/v1/transfers" \
  -H "Content-Type: application/json" \
  -d '{
    "from_account_id": 1,
    "to_account_id": 2,
    "amount": 250.00
  }'
```

### Step 4: Check Balance
```bash
curl -X GET "http://localhost:8000/v1/accounts/1/balance"

curl -X GET "http://localhost:8000/v1/accounts/2/balance"
```

### Step 5: View Transfer History
```bash
curl -X GET "http://localhost:8000/v1/accounts/1/transfers"

curl -X GET "http://localhost:8000/v1/accounts/2/transfers"
```

---

## Error Handling

The API uses standard HTTP status codes and includes detailed error messages:

| Status Code | Description |
|------------|-------------|
| 200 | OK - Request successful |
| 201 | Created - Resource created successfully |
| 400 | Bad Request - Invalid input or business logic violation |
| 404 | Not Found - Resource doesn't exist |
| 422 | Unprocessable Entity - Validation error |

**Error Response Format**:
```json
{
  "detail": "Insufficient funds. Available: 100, Requested: 500"
}
```

---

## Project Structure

```
account-management-service/
├── src/account_management_service/
│   ├── api/
│   │   └── v1/
│   │       ├── __init__.py
│   │       └── routes.py              # HTTP endpoints
│   ├── services/
│   │   ├── account_service.py         # Account business logic
│   │   ├── customer_service.py        # Customer business logic
│   │   ├── transfer_service.py        # Transfer business logic
│   │   └── banking_service.py         # Orchestrator service
│   ├── repositories/
│   │   ├── account_repo.py            # Account data access
│   │   ├── customer_repo.py           # Customer data access
│   │   └── transfer_repo.py           # Transfer data access
│   ├── models/
│   │   ├── account.py                 # Account DB model
│   │   ├── customer.py                # Customer DB model
│   │   └── transfer.py                # Transfer DB model
│   ├── schemas/
│   │   ├── account.py                 # Account request/response schemas
│   │   └── transfer.py                # Transfer request/response schemas
│   ├── database/
│   │   └── db.py                      # Database configuration
│   ├── core/
│   │   └── config.py                  # Application settings
│   └── main.py                        # Application entry point
├── pyproject.toml                     # Project configuration & dependencies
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

### Format Code
```bash
uv run black .
```

---

## Database

The application uses **SQLite** by default (stored as `account_management.db`).

To switch to **PostgreSQL**, update `DATABASE_URL` in `src/account_management_service/core/config.py`:

```python
DATABASE_URL: str = "postgresql://user:password@localhost:5432/account_management"
```

---

## Performance Notes

- Transfers are validated for sufficient funds before execution
- Transfer history is indexed by account_id and ordered by timestamp
- Database uses foreign keys to maintain referential integrity

---

## Support & Issues

For issues or questions, please refer to the interactive API documentation at:
- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`


### Architecture flow
 
Clients (Web/Mobile) ------------> LoadBalancer --------> account-management-service (Routes -> Schemas -> Service -> Repositories -> Models)
              


