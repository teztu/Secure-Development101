
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from config import Settings


settings = Settings() 

# 1. First step is to create the engine. 
Engine = create_engine(settings.get_postgres_url().render_as_string(hide_password=False))

SessionLocal = sessionmaker(bind=Engine)


Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


