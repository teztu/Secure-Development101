# This is the main entry point for the API using fastapi

from fastapi import FastAPI

from src.bank_account.accountEndpoints import bankaccount_router
from utils.constants import Endpoints
import uvicorn
from src.user.userEndpoints import user_router


bank_app = FastAPI(
    title="Voting App",
    description="API for the BANK application",
    version="1.0.0",
    contact={
        "name": "API Support",
        "url": "http://www.example.com/support",
        "email": "support@example.com",
    },
    docs_url="/docs",
    redoc_url="/redoc",
)


# Attaching routers
bank_app.include_router(user_router)
bank_app.include_router(bankaccount_router)
bank_app.include_router(transfer_router)



@bank_app.get(Endpoints.ROOT)
def read_root():
    return {"message": "Welcome to the Bank Account app!"}


if __name__ == "__main__":
    uvicorn.run("main:voting_app", host="0.0.0.0", port=8000, reload=True)