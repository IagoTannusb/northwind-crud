import streamlit as st
import requests
import pandas as pd
import time

# Configurações Iniciais
st.set_page_config(page_title="Northwind - Gerenciador de Produtos", layout="wide")

API_URL = "http://localhost:8000/products/"

st.title("📦 Northwind CRUD - Gestão de Produtos")

# --- FUNÇÕES DE APOIO ---
def fetch_products():
    """Busca a lista de todos os produtos na API"""
    try:
        response = requests.get(API_URL)
        if response.status_code == 200:
            return response.json()
        return []
    except Exception as e:
        st.error(f"Erro ao conectar com a API: {e}")
        return []

def fetch_single_product(product_id):
    """Busca um produto específico pelo ID na API"""
    try:
        response = requests.get(f"{API_URL}{product_id}")
        if response.status_code == 200:
            return response.json()
        return None
    except Exception as e:
        return None

# --- SEÇÃO 1: BUSCA INDIVIDUAL ---
st.header("Busca Rápida por ID")
col_search, _ = st.columns([1, 2])
with col_search:
    search_id = st.number_input("Digite o ID do Produto", min_value=1, step=1, key="search_id_input")
    if st.button("Buscar Produto"):
        product = fetch_single_product(search_id)
        if product:
            st.success(f"Produto encontrado: **{product['product_name']}**")
            
            # Ajustando o layout das métricas para dar mais espaço (apenas 2 colunas largas)
            m1, m2 = st.columns([1, 1])
            with m1:
                st.metric("Preço Unitário", f"R$ {product['unit_price']:.2f}")
            with m2:
                st.metric("Estoque Disponível", f"{product['units_in_stock']} un")
            
            st.info(f"Pertence à Categoria ID: {product['category_id']}")
        else:
            st.error("❌ Produto não encontrado.")

st.divider()

# --- SIDEBAR: CADASTRAR NOVO PRODUTO ---
st.sidebar.header("🆕 Cadastrar Novo Produto")
with st.sidebar.form("form_create", clear_on_submit=True):
    name = st.text_input("Nome do Produto", placeholder="Ex: Café Arábica")
    price = st.number_input("Preço Unitário", min_value=0.0, format="%.2f", value=0.0)
    stock = st.number_input("Unidades em Estoque", min_value=0, step=1, value=0)
    category_id = st.number_input("ID da Categoria", min_value=1, step=1, value=1)
    supplier_id = st.number_input("ID do Fornecedor", min_value=1, step=1, value=1)
    
    submit_btn = st.form_submit_button("Cadastrar")
    
    if submit_btn:
        if not name:
            st.sidebar.warning("⚠️ Nome é obrigatório!")
        else:
            new_product = {
                "product_name": name,
                "unit_price": price,
                "units_in_stock": stock,
                "category_id": category_id,
                "supplier_id": supplier_id,
                "discontinued": 0
            }
            resp = requests.post(API_URL, json=new_product)
            if resp.status_code == 200:
                st.sidebar.success("✅ Produto cadastrado!")
                time.sleep(1)
                st.rerun()
            else:
                st.sidebar.error(f"❌ Erro ao cadastrar: {resp.text}")

# --- SEÇÃO 2: LISTAGEM COMPLETA ---
st.header("Lista Completa de Produtos")
products = fetch_products()

if products:
    df = pd.DataFrame(products)
    
    # Configurando a exibição da tabela para ser mais legível e profissional
    st.dataframe(
        df, 
        column_order=("product_id", "product_name", "unit_price", "units_in_stock", "category_id"),
        column_config={
            "product_id": st.column_config.NumberColumn("ID", width="small"),
            "product_name": st.column_config.TextColumn("Nome do Produto", width="large"),
            "unit_price": st.column_config.NumberColumn("Preço", format="R$ %.2f", width="medium"),
            "units_in_stock": st.column_config.NumberColumn("Estoque", width="small"),
            "category_id": st.column_config.NumberColumn("Cat ID", width="small"),
        },
        use_container_width=True, 
        hide_index=True
    )
else:
    st.info("Nenhum produto encontrado ou API offline.")

# --- SEÇÃO 3: AÇÕES (DELETAR / ATUALIZAR) ---
st.divider()
col1, col2 = st.columns(2)

with col1:
    st.subheader("Deletar Produto")
    del_id = st.number_input("ID do produto para remover", min_value=1, step=1, key="del_id_input")
    if st.button("Remover Produto", type="secondary"):
        resp = requests.delete(f"{API_URL}{del_id}")
        if resp.status_code == 200:
            st.success(f"✅ Produto {del_id} removido!")
            time.sleep(1)
            st.rerun()
        else:
            st.error("❌ Produto não encontrado ou erro na API.")

with col2:
    st.subheader("Atualizar Preço/Estoque")
    up_id = st.number_input("ID do produto para atualizar", min_value=1, step=1, key="up_id_input")
    new_price = st.number_input("Novo Preço", min_value=0.0, format="%.2f", key="up_price_input")
    new_stock = st.number_input("Novo Estoque", min_value=0, step=1, key="up_stock_input")
    
    if st.button("Atualizar Dados", type="primary"):
        update_data = {
            "unit_price": new_price,
            "units_in_stock": new_stock
        }
        resp = requests.patch(f"{API_URL}{up_id}", json=update_data)
        if resp.status_code == 200:
            st.success(f"✅ Produto {up_id} atualizado!")
            time.sleep(1)
            st.rerun()
        else:
            st.error("❌ Erro ao atualizar produto.")
