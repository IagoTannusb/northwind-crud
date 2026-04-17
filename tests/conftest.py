import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from main import app
from app.core.database import Base, get_db

# 1. Configura banco SQLite em memória para os testes
SQLALCHEMY_DATABASE_URL = "sqlite://"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# 2. Cria as tabelas no SQLite (baseado nos seus models)
Base.metadata.create_all(bind=engine)

# 3. Dependência que substitui o get_db real pelo de teste
def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

# 4. Aplica a substituição na aplicação FastAPI
app.dependency_overrides[get_db] = override_get_db

@pytest.fixture
def client():
    """Retorna um TestClient que aponta para o banco de teste"""
    return TestClient(app)

@pytest.fixture
def db_session():
    """Retorna uma sessão do banco de teste limpa para cada teste"""
    session = TestingSessionLocal()
    try:
        yield session
    finally:
        session.close()
        # Opcional: Limpar dados se necessário
        Base.metadata.drop_all(bind=engine)
        Base.metadata.create_all(bind=engine)
