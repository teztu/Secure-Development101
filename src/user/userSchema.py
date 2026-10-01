# Request- og response-modeller for user-endepunktene.
# Samme mønster som src/admin/adminSchema.py, men uten MFA.
#
# HVA SKAL HER:
#   UserRegData(name, email, password)
#   UserRegResponse(message, name, email)
#   UserLoginData(email, password)
#   UserLoginResponse(message, token)
#   UserInfoResponse(message, user_payload: dict)
