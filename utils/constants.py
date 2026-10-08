#constants brukes til å lage felles navn som importeres inn i endepunkter
#dette gjøres for å holde alt felles
#EKSMEPEL:
#from utils.constants import Endpoints

#@user_router.post(Endpoints.LOGIN)     # blir til "/login"


class Endpoints:
    ADMIN = "/admin"
    ROOT = "/"
    USER = "/user"
    REGISTER = "/register"
    LOGIN = "/login"
    VALIDATE = "/validate"
    INFO= "/info"
    DELETE= "/delete"
    MFA= "/MFA"
    CANDIDATE= "/candidate"
    VOTES="/votes"
    VOTE="/vote"


class Tables:
    ADMIN = "admin"
    USER = "user"
    CANDIDATE= "candidate"
    VOTES= "votes"


class Columns:
    ADMIN_ID = "admin_id"
    USER_ID= "user_id"
    EMAIL = "email"
    HASHED_PASSWORD = "hashed_password"
    NAME = "name"
    CREATED_AT = "created_at"
    UPDATED_AT = "updated_at"
    DELETED_AT = "deleted_at"
    NOTE = "note"
    MFA_HASH="mfa_hash"
    MFA_EXPIRY="mfa_expiry"
    MFA_ATTEMPTS="mfa_attempts"
    CANDIDATE_ID="candidate_id"
    VOTE_ID="vote_id"


class ForeignKeys:
    CANDIDATE_ADMIN = f"{Tables.ADMIN}.{Columns.ADMIN_ID}"
    CANDIDATE_ID = f"{Tables.CANDIDATE}.{Columns.CANDIDATE_ID}"
