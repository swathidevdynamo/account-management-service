from fastapi import FastAPI
from account_management_service.database.db import Base, engine
from account_management_service.api.v1 import router
from account_management_service.core.logging import configure_logging
from account_management_service.core.middleware import RequestContextMiddleware
configure_logging()


app = FastAPI(
    title="Bank Account API",
    description="Create accounts, transfer money, view balances & history",
    version="1.0.0"
)

app.add_middleware(RequestContextMiddleware)


app.include_router(router)

@app.on_event("startup")
def startup():
    """
    Application startup event handler.
    """
    try:
        Base.metadata.create_all(bind=engine)
    except Exception as e:
        raise e


def run_server():
    import uvicorn
    import logging
    
    # Suppress watchfiles "change detected" messages
    logging.getLogger("watchfiles.main").setLevel(logging.WARNING)
    
    uvicorn.run(
        "account_management_service.main:app",
        host="0.0.0.0",
        port=8077,
        reload=True
    )

