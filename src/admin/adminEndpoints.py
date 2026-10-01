# Admin-endepunktene.
# Mønster: lærerens adminEndpoints.py og sjekklisten øverst i den filen.
#   admin_router = APIRouter(prefix=Endpoints.ADMIN, tags=["admin"])
#
# HVA SKAL HER:
#
#   POST  /admin/register              201
#     Avvis med 409 hvis e-posten finnes. Hash passordet og lagre.
#
#   POST  /admin/request-mfa           200   <- nytt
#     1. Finn admin og verifiser passordet.
#     2. Lag koden med generate_mfa_code().
#     3. Lagre mfa_code_hash, mfa_expires_at (nå + MFA_CODE_EXPIRE_MINUTES) og mfa_attempts = 0.
#     4. Send koden med send_mfa_email().
#
#   POST  /admin/login                 200
#     1. Finn admin og verifiser passordet.
#     2. Sjekk MFA: koden finnes, er ikke utløpt, og mfa_attempts < MFA_MAX_ATTEMPTS.
#     3. Verifiser koden mot mfa_code_hash. Ved feil: mfa_attempts += 1, commit, og svar 401.
#     4. Ved suksess: nullstill MFA-kolonnene, slik at koden bare kan brukes én gang.
#        Returner token fra generate_admin_jwt().
#
#   GET   /admin/info        [Auth]    200
#     Depends(validate_admin_jwt). Sjekk at admin finnes. Returner payload.
#
#   DELETE /admin/           [Auth]    204
#     Depends(validate_admin_jwt). Slett admin. Ved feil: rollback og 500.
#
# SIKKERHET:
#   Bruk SAMME feilmelding ("Invalid email or password.") når e-posten ikke finnes og når passordet er feil.
#   Ellers kan login-endepunktet brukes til å finne ut hvilke e-poster som er registrert (user enumeration).
