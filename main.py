from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.database import engine, Base
from app.api.router import router as product_router

# Cria as tabelas no banco de dados se elas não existirem
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Northwind CRUD API",
    description="Uma API para gerenciar produtos usando o banco de dados Northwind",
    version="1.0.0"
)

# Configuração de CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Permite todas as origens (Streamlit, etc.)
    allow_credentials=True,
    allow_methods=["*"],  # Permite todos os métodos (GET, POST, PATCH, DELETE)
    allow_headers=["*"],  # Permite todos os cabeçalhos
)

@app.get("/")
def read_root():
    return {"status":"API ta UP", "docs": "/docs"}

app.include_router(product_router)