# This is the main entry point for the API using fastapi

from fastapi import FastAPI, status

from src.bank_account.accountEndpoints import bankaccount_router
from utils.constants import Endpoints
import uvicorn
from src.user.userEndpoints import user_router
from src.transfer.transferEndpoints import transfer_router
import sentry_sdk
from config import Settings

settings = Settings()


if settings.SENTRY_DSN:
    sentry_sdk.init(

        dsn=settings.SENTRY_DSN,
        send_default_pii=False,
        enable_logs=True,
    )



bank_app = FastAPI(
    title="Bank App",
    description="API for the BANK application",
    version="1.0.0",
    contact={
        "name": "API Support",
        "url": "http://www.example.com/support",
        "email": "support@example.com",
    },
    docs_url="/mc101-docs",
    redoc_url="/redoc",
)


# Attaching routers
bank_app.include_router(user_router)
bank_app.include_router(bankaccount_router)
bank_app.include_router(transfer_router)




@bank_app.get(Endpoints.ROOT)
def read_root():
    """
    Input: None
    Output: HTTP 200 + welcome message.
    Description: Welcomes the user to the bank application!!
    """
    return {"message": "Welcome to the Bank Account app!"}

@bank_app.get(Endpoints.HEALTH, status_code=status.HTTP_200_OK)
def health():
    """
    Input: None
    Output: HTTP 200 - JSON Response with the health status
    Description: Healthcheck to confirm application responds to requests
    If no 200 status code, the n
    """
    return {"status": "ok"}


##Trigger an intentional error to verify Sentry integration
"""
@bank_app.get("/sentry-debug")
async def trigger_error():
    #Trigger an intentional error to verify Sentry integration
    division_by_zero = 1 / 0
"""


if __name__ == "__main__":
    uvicorn.run("main:bank_app", host="0.0.0.0", port=8000, reload=True)