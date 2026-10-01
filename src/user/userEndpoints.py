# User-endepunktene.
# Samme mønster som src/admin/adminEndpoints.py, men uten MFA.
#   user_router = APIRouter(prefix=Endpoints.USER, tags=["user"])
#
# HVA SKAL HER:
#   POST   /user/register          201   409 hvis e-posten finnes
#   POST   /user/login             200   e-post og passord -> token fra generate_user_jwt()
#   GET    /user/info     [Auth]   200   Depends(validate_user_jwt)
#   DELETE /user/         [Auth]   204   Depends(validate_user_jwt)
