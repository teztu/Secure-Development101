# Request- og response-modeller for admin-endepunktene.
# Mønster: lærerens adminSchema.py. Bruk EmailStr for e-post og SecretStr for passord og koder.
#
# HVA SKAL HER:
#   AdminRegData(name, email, password)
#   AdminRegResponse(message, name, email)
#
#   AdminMFARequestData(email, password)       <- nytt
#   AdminMFARequestResponse(message)           <- nytt
#
#   AdminLoginData(email, password, mfa_code)  <- mfa_code er nytt
#   AdminLoginResponse(message, token)
#
#   AdminInfoResponse(message, admin_payload: dict)
