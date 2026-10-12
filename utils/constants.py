#constants brukes til å lage felles navn som importeres inn i endepunkter
#dette gjøres for å holde alt felles
#EKSMEPEL:
#from utils.constants import Endpoints

#@user_router.post(Endpoints.LOGIN)     # blir til "/login"


class Endpoints:
    ROOT = "/"
    USER = "/user"
    REGISTER = "/register"
    LOGIN = "/login"
    VALIDATE = "/validate"
    LOGOUT = "/logout"
    ACCOUNT= "/account"
    ACCOUNT_ID = "/{account_id}"
    TRANSFER = "/transfer"
    HEALTH= "/health"





class Tables:
    USER = "user"
    ACCOUNT= "account"
    TRANSFER= "transfer"



class Columns:

    USER_ID= "user_id"
    EMAIL = "email"
    HASHED_PASSWORD = "hashed_password"
    NAME = "name"
    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"
    DELETED_AT = "deleted_at"
    ENCRYPTED_NOTE = "encrypted_note"
    ADDRESS="address"
    TOKEN_VERSION="token_version"
    ACCOUNT_ID="account_id"
    ACCOUNT_BALANCE= "balance"
    TRANSFER_ID = "transfer_id"
    RECIPIENT_ACCOUNT_ID = "recipient_account_id"
    SENDER_ACCOUNT_ID = "sender_account_id"
    TRANSFER_AMOUNT ="transfer_amount"




class ForeignKeys:
    ACCOUNT_USER = f"{Tables.USER}.{Columns.USER_ID}"
    TRANSFER_ACCOUNT = f"{Tables.ACCOUNT}.{Columns.ACCOUNT_ID}"
