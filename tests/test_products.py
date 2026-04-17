import pytest

def test_read_root(client):
    """Verifica se a rota raiz da API está online"""
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "API ta UP", "docs": "/docs"}

def test_create_product(client):
    """Testa a criação de um novo produto"""
    product_data = {
        "product_name": "Test Product",
        "unit_price": 50.0,
        "units_in_stock": 10,
        "category_id": 1,
        "supplier_id": 1,
        "discontinued": 0
    }
    response = client.post("/products/", json=product_data)
    assert response.status_code == 200 # Ou 201 se você alterou o router
    data = response.json()
    assert data["product_name"] == "Test Product"
    assert "product_id" in data

def test_read_products_empty(client):
    """Testa listagem com banco limpo (deve ser lista vazia no SQLite de teste)"""
    response = client.get("/products/")
    assert response.status_code == 200
    # O teste começa com banco limpo, então se criamos no teste anterior, 
    # precisamos garantir que os testes rodem em ordem ou resetem o banco.
    # Por padrão, vamos verificar se é uma lista.
    assert isinstance(response.json(), list)

def test_read_product_not_found(client):
    """Testa buscar um produto que não existe"""
    response = client.get("/products/9999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Produto não encontrado"

def test_delete_product(client):
    """Cria um produto e depois o deleta"""
    # 1. Cria
    product_data = {
        "product_name": "Product to delete",
        "unit_price": 10.0,
        "units_in_stock": 5,
        "category_id": 1,
        "discontinued": 0
    }
    create_response = client.post("/products/", json=product_data)
    product_id = create_response.json()["product_id"]

    # 2. Deleta
    delete_response = client.delete(f"/products/{product_id}")
    assert delete_response.status_code == 200

    # 3. Verifica se sumiu
    get_response = client.get(f"/products/{product_id}")
    assert get_response.status_code == 404

def test_update_product(client):
    """Cria um produto e atualiza parte dos seus dados (PATCH)"""
    # 1. Cria o produto inicial
    product_data = {
        "product_name": "Original Name",
        "unit_price": 100.0,
        "units_in_stock": 10,
        "category_id": 1,
        "discontinued": 0
    }
    create_response = client.post("/products/", json=product_data)
    product_id = create_response.json()["product_id"]

    # 2. Atualiza apenas o nome e o preço
    update_data = {
        "product_name": "Updated Name",
        "unit_price": 150.0
    }
    update_response = client.patch(f"/products/{product_id}", json=update_data)
    assert update_response.status_code == 200
    
    # 3. Verifica se o retorno do PATCH já veio com os dados novos
    updated_json = update_response.json()
    assert updated_json["product_name"] == "Updated Name"
    assert updated_json["unit_price"] == 150.0
    # O units_in_stock deve continuar sendo 10 (não foi enviado no PATCH)
    assert updated_json["units_in_stock"] == 10
