# 📦 Northwind CRUD API & Dashboard

Este projeto consiste em uma solução para gerenciamento de produtos utilizando o banco de dados clássico **Northwind**. A aplicação foi construída, separando o **Backend (FastAPI)** do **Frontend (Streamlit)**, garantindo uma interface rápida, documentada e testada.

---

## 🚀 Sobre o Projeto

O objetivo deste projeto foi desenvolver um sistema CRUD (Create, Read, Update, Delete) que permite a gestão de inventário. A parte técnica contem a implementação de uma camada de validação e testes automatizados.

### Principais Funcionalidades:
*   **Gestão de Produtos:** Cadastro, listagem, atualização parcial (PATCH) e remoção de itens.
*   **Busca Rápida:** Consulta individual de produtos via ID com exibição de métricas formatadas.
*   **Validação de Dados:** Garantia de integridade com tipos estáticos e modelos Pydantic.
*   **Interface Visual:** Dashboard interativo para operações sem necessidade de código ou ferramentas externas.
*   **Testes Automatizados:** Cobertura completa das rotas da API utilizando banco de dados SQLite em memória.

---

## 🛠️ Tecnologias Utilizadas

| Ferramenta | Descrição |
| :--- | :--- |
| **Python 3.12** | Linguagem base do projeto |
| **FastAPI** | Framework para criação da API REST |
| **Streamlit** | Interface visual (Dashboard) para o usuário final |
| **PostgreSQL** | Banco de dados relacional (Dockerizado) |
| **SQLAlchemy** | ORM para mapeamento e manipulação do banco |
| **Pydantic** | Validação de schemas e contratos de dados |
| **Pytest** | Framework de testes unitários e de integração |
| **Docker** | Containerização do banco de dados |
| **Gemini CLI** | Assistente de IA para revisão de código, desenvolvimento do Frontend e Testes |

---

## 📂 Estrutura do Projeto

```text
├── app/
│   ├── api/            # Rotas e Endpoints da API (FastAPI)
│   ├── core/           # Lógica de Banco, CRUD, Models e Schemas
│   └── views/          # Interface Streamlit (Frontend)
├── tests/              # Testes automatizados com Pytest
├── main.py             # Ponto de entrada da API
└── docker-compose.yml  # Configuração do banco PostgreSQL
```

---

## ⚙️ Como Executar

### 1. Clonar o Repositório
```bash
git clone https://github.com/IagoTannusb/northwind-crud.git
cd northwind-crud
```

### 2. Configurar o Banco de Dados (Docker)
Certifique-se de que o Docker está rodando e inicie o PostgreSQL:
```bash
docker-compose up -d
```

### 3. Instalar Dependências
Recomenda-se o uso do `uv` ou `pip`:
```bash
uv sync  # ou pip install -r requirements.txt
```

### 4. Iniciar a API (Backend)
```bash
uvicorn main:app --reload
```
A documentação interativa (Swagger) estará disponível em: [http://localhost:8000/docs](http://localhost:8000/docs)

### 5. Iniciar o Dashboard (Frontend)
Abra um novo terminal e execute:
```bash
streamlit run app/views/products_ui.py
```
O dashboard abrirá automaticamente em: [http://localhost:8501](http://localhost:8501)

---

## 🧪 Rodando os Testes

Os testes utilizam um banco SQLite em memória, garantindo que os dados reais do Northwind não sejam afetados.
```bash
PYTHONPATH=. pytest tests/
```
---

## 🖼️ Interface do Projeto

![Dashboard do Projeto](./assets/img.png)

