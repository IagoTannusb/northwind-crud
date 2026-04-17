from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime
from sqlalchemy.sql import func
from app.core.database import Base

class Category(Base):
    __tablename__ = 'categories'
    

    category_id = Column(Integer, primary_key=True, index=True)
    category_name = Column(String(15), nullable=False)
    description = Column(String, nullable=False) 

class Product(Base):
    __tablename__ = 'products'

    product_id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String, nullable=False)
    category_id = Column(Integer, ForeignKey('categories.category_id'), nullable=False)
    supplier_id = Column(Integer)
    unit_price = Column(Float, nullable=False)
    units_in_stock = Column(Integer, nullable=False)
    discontinued = Column(Integer, nullable=False, default=0)