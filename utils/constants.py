# Alle faste strenger samles her (lærerens sjekkliste punkt 1).
# Endrer du en URL eller et kolonnenavn, gjør du det ett sted.
#
# HVA SKAL HER:
#   class Endpoints:
#       ROOT, ADMIN, USER, REGISTER, LOGIN, INFO (eller VALIDATE som læreren), REQUEST_MFA
#
#   class Tables:
#       ADMIN, USER
#       OBS: "user" er et reservert ord i Postgres. Bruk heller "users".
#
#   class Columns:
#       ADMIN_ID, USER_ID, EMAIL, NAME, HASHED_PASSWORD,
#       CREATED_AT, UPDATED_AT, DELETED_AT,
#       MFA_CODE_HASH, MFA_EXPIRES_AT, MFA_ATTEMPTS
