from pydantic import BaseModel, NonNegativeFloat, NonNegativeInt, Field
from typing import Optional


class CategoryBase(BaseModel):
    category_name: str = Field(..., max_length=15)
    description: str

class CategoryCreate(CategoryBase):
    pass 

class CategoryResponse(CategoryBase):
    category_id: int

    class Config:
        from_attributes = True
    
class ProductBase(BaseModel):
    product_name: str = Field(..., min_length=1, max_length=40)
    unit_price: NonNegativeFloat
    units_in_stock: NonNegativeInt
    category_id: int
    supplier_id: Optional[int] = None
    discontinued: int = 0

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):
    """Schema para atualização parcial (PATCH)"""
    product_name: Optional[str] = Field(None, min_length=1, max_length=40)
    unit_price: Optional[NonNegativeFloat] = None
    units_in_stock: Optional[NonNegativeInt] = None
    category_id: Optional[int] = None
    supplier_id: Optional[int] = None
    discontinued: Optional[int] = None

class ProductResponse(ProductBase):
    product_id: int
    
    class Config: 
        from_attributes = True
        