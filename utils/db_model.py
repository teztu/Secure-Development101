# SQLAlchemy-modellene, altså tabellene i databasen.
# Mønster: lærerens Admin-klasse i utils/db_model.py.
# Alle klasser arver fra Base i utils/db.py.
#
# HVA SKAL HER:
#   class Admin(Base):
#       admin_id, email (unique, index), name, hashed_password,
#       created_at, updated_at, deleted_at
#       + MFA-kolonner (nye for Task 1):
#         mfa_code_hash   String, nullable                   -> den HASHEDE engangskoden, aldri klartekst
#         mfa_expires_at  TIMESTAMP(timezone=True), nullable -> når koden slutter å gjelde
#         mfa_attempts    Integer, default 0                 -> antall gale forsøk, stopper brute force
#
#   class User(Base):
#       user_id, email (unique, index), name, hashed_password,
#       created_at, updated_at, deleted_at
#
# ETTER ENDRINGER I DENNE FILEN (i task1/, med databasen kjørende):
#   poetry run alembic revision --autogenerate -m "beskrivelse"
#   poetry run alembic upgrade head
