from pydantic import BaseModel
from typing import List, Optional

# Schemas for Category
class CategoryBase(BaseModel):
    name: str
    description: str

class CategoryCreate(CategoryBase):
    pass

class Category(CategoryBase):
    id: int

    class Config:
        orm_mode = True  # CORRECTO para permitir cargar desde ORM


# Updated schemas for Product
class ProductBase(BaseModel):
    name: str
    price: float
    description: str
    category_id: Optional[int] = None

class ProductCreate(ProductBase):
    pass

class Product(ProductBase):
    id: int

    class Config:
        orm_mode = True



class ProductUpdate(BaseModel):
    name: Optional[str] = None
    price: Optional[float] = None
    description: Optional[str] = None
    category_id: Optional[int] = None

# Product with included category info
class ProductWithCategory(ProductBase):
    id: int
    category: Optional[Category] = None

    class Config:
        orm_mode = True

# Category with list of products
class CategoryWithProducts(Category):
    products: List[ProductBase] = []

    class Config:
        orm_mode = True
