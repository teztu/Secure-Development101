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
    INFO= "/info"
    DELETE= "/delete"
    UPDATE= "/update"




class Tables:
    USER = "user"



class Columns:

    USER_ID= "user_id"
    EMAIL = "email"
    HASHED_PASSWORD = "hashed_password"
    NAME = "name"
    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"
    DELETED_AT = "deleted_at"
    NOTE = "note"
    ADDRESS="address"


class ForeignKeys:
    CANDIDATE_ADMIN = f"{Tables.ADMIN}.{Columns.ADMIN_ID}"
    CANDIDATE_ID = f"{Tables.CANDIDATE}.{Columns.CANDIDATE_ID}"
