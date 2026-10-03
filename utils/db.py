# Databaseoppsett (lærerens utils/db.py, uten den gamle FakeDB-koden).

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from config import Settings

settings = Settings()

# 1. Engine: selve tilkoblingen til Postgres.
Engine = create_engine(settings.get_postgres_url().render_as_string(hide_password=False))

# 2. SessionLocal: en "fabrikk" som lager én DB-session per request.
SessionLocal = sessionmaker(bind=Engine)

# 3. Base: alle modellene i utils/db_model.py arver fra denne, slik at Alembic finner dem.
Base = declarative_base()


# Brukes i endepunktene med db=Depends(get_db).
# yield gir sessionen til endepunktet; finally lukker den uansett om det gikk bra eller ikke.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
