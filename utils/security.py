# Sikkerhetsfunksjoner som resten av appen bruker.
# Mønster: lærerens utils/security.py.
#
# HVA SKAL HER:
#
#   Passord (fra læreren):
#     hash_context()                   -> CryptContext(schemes=["bcrypt", ...], deprecated="auto")
#     hash_password(password)          -> str
#     verify_and_update_password(...)  -> (verified, hash)
#       OBS: Funksjonen returnerer en TUPLE. Pakk den ut: verified, new_hash = ...
#            "if not tuple" er alltid False, og da godtas ethvert passord.
#
#   JWT (to varianter, hver med sin egen secret):
#     generate_admin_jwt(payload: AdminJWTPayload) -> str   (ADMIN_JWT_SECRET)
#     generate_user_jwt(payload: UserJWTPayload)   -> str   (USER_JWT_SECRET)
#     oauth2_schema = HTTPBearer()
#     validate_admin_jwt(header=Depends(oauth2_schema)) -> AdminJWTPayload, eller 401
#     validate_user_jwt(header=Depends(oauth2_schema))  -> UserJWTPayload, eller 401
#
#   MFA:
#     generate_mfa_code() -> str med 6 siffer, laget med modulen "secrets" (IKKE "random")
#     Koden hashes med hash_password() før den lagres, på samme måte som et passord.
