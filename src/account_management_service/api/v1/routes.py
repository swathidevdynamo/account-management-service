from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from decimal import Decimal
from account_management_service.database.db import get_db
from account_management_service.services.banking_service import BankingService
from account_management_service.schemas.account import CreateAccountRequest, AccountResponse, BalanceResponse
from account_management_service.schemas.transfer import TransferRequest, TransferResponse
from account_management_service.core.exceptions import DomainError
from account_management_service.core.idempotency import idempotency_cache

router = APIRouter(prefix="/v1")


@router.post("/accounts", response_model=AccountResponse, status_code=201)
def create_account(payload: CreateAccountRequest, db: Session = Depends(get_db)):
    try:
        service = BankingService(db)
        account, name = service.create_customer_account(payload, payload.initial_deposit)
        return AccountResponse(id=account.id, name=name, balance=account.balance)
    except DomainError as e:
        raise HTTPException(status_code=404, detail=e.args[0])


@router.post("/transfers", response_model=TransferResponse, status_code=201)
def transfer_money(payload: TransferRequest, db: Session = Depends(get_db)):
    # Check idempotency - return cached response if key was already processed
    if payload.idempotency_key:
        cached = idempotency_cache.get(payload.idempotency_key)
        if cached:
            return cached
    
    try:
        service = BankingService(db)
        transfer = service.transfer(payload.from_account_id, payload.to_account_id, payload.amount)
        response = TransferResponse.model_validate(transfer)
        
        # Cache response for idempotency
        if payload.idempotency_key:
            idempotency_cache.set(payload.idempotency_key, response)
        
        return response
    except DomainError as e:
        raise HTTPException(status_code=404, detail=e.args[0])
    

@router.get("/accounts/{account_id}/balance", response_model=BalanceResponse)
def get_balance(account_id: int, db: Session = Depends(get_db)):
    try: 
        service = BankingService(db)
        balance = service.get_balance(account_id)
        return BalanceResponse(account_id=account_id, balance=balance)
    except DomainError as e:
        raise HTTPException(status_code=404, detail=e.args[0])
    

@router.get("/accounts/{account_id}/transfers", response_model=list[TransferResponse])
def get_transfer_history(account_id: int, db: Session = Depends(get_db)):
    try: 
        service = BankingService(db)
        return service.get_history(account_id)
    except DomainError as e:
        raise HTTPException(status_code=404, detail=e.args[0])

@router.patch("/accounts/{account_id}/deposit", response_model=BalanceResponse)
def deposit_amount(account_id: int, amount:Decimal, db:Session = Depends(get_db)):
    try:
        service = BankingService(db)
        new_balance = service.deposit(account_id, amount)
        return BalanceResponse(account_id=account_id, balance=new_balance)
    except DomainError as e:
        print(f"account.deposit.error: {e}")
        raise HTTPException(status_code=404, detail=e.args[0])