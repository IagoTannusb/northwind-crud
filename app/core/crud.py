from sqlalchemy.orm import Session
from sqlalchemy import func
from .models import Product, Category
from .schemas import ProductCreate, ProductUpdate

def get_products(db: Session):
    """Retorna a lista completa de produtos cadastrados no banco de dados"""
    return db.query(Product).all()

def get_product(db: Session, product_id: int):
    """
    Busca um produto específico pelo seu ID (Primary Key).
    Retorna None caso o produto não seja encontrado.
    """
    return db.query(Product).filter(Product.product_id == product_id).first()

def create_product(db: Session, product: ProductCreate):
    """
    Cria um novo produto no banco de dados.
    Como o product_id no banco original não é SERIAL, buscamos o maior atual e somamos 1.
    """
    # Busca o maior product_id atual
    max_id = db.query(func.max(Product.product_id)).scalar() or 0
    new_id = max_id + 1

    # Converte o schema em um dicionário e adiciona o novo ID
    product_data = product.model_dump()
    db_product = Product(product_id=new_id, **product_data)

    db.add(db_product)  
    db.commit()
    db.refresh(db_product)

    return db_product

def delete_product(db: Session, product_id: int):
    """
    Remove um produto do banco de dados baseado no ID informado.
    Retorna o objeto removido ou None se não existir.
    """
    db_product = db.query(Product).filter(Product.product_id == product_id).first()

    if db_product:
        db.delete(db_product)
        db.commit()
    
    return db_product

def update_product(db: Session, product_id: int, product: ProductUpdate):
    """
    Atualiza os dados de um produto existente.
    Suporta atualizações parciais (PATCH) atualizando apenas os campos enviados.
    """
    db_product = db.query(Product).filter(Product.product_id == product_id).first()

    if db_product is None:
        return None
    
    # O exclude_unset=True evita que campos não enviados no JSON sobrescrevam dados com None
    update_data = product.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(db_product, key, value)

    db.commit()
    db.refresh(db_product)
    
    return db_product

def get_categories(db: Session):
    """
    Retorna todas as categorias ordenadas por nome.
    Útil para popular componentes de seleção (dropdowns) na interface.
    """
    return db.query(Category).order_by(Category.category_name).all()
