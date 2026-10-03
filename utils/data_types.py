# Pydantic-modeller for det som ligger INNI JWT-tokenet (payload).
# Mønster: lærerens AdminJWTPayload.
#
# HVA SKAL HER:
#   class AdminJWTPayload(BaseModel):  email, exp
#   class UserJWTPayload(BaseModel):   email, exp
#
# OBS (feil i lærerens versjon):
#   exp = datetime.now() + timedelta(...) som vanlig standardverdi regnes ut ÉN gang, når serveren starter.
#   Bruk Field(default_factory=lambda: datetime.now(timezone.utc) + timedelta(days=...)),
#   så får hvert token sin egen utløpstid, i UTC.
