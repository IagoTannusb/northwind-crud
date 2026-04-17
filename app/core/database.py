from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import sys 


POSTGRES_DATABASE_URL = 'postgresql+psycopg2://postgres:postgres@localhost:55432/northwind'

engine = create_engine(POSTGRES_DATABASE_URL)

try:
    with engine.connect() as connection:
        print("✅ Conexão estabelecida com sucesso")
except Exception as e:
    print(f"❌ Erro ao conectar: {e}")

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base() 

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()