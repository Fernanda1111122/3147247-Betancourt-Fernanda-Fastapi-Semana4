from sqlalchemy.orm import Session, joinedload
import models, schemas

# CRUD functions for Categories
def create_category(db: Session, category: schemas.CategoryCreate):
    """Create a new category"""
    db_category = models.Category(**category.dict())
    db.add(db_category)
    db.commit()
    db.refresh(db_category)
    return db_category

def get_categories(db: Session):
    """Get all categories"""
    return db.query(models.Category).all()

def get_category(db: Session, category_id: int):
    """Get category by ID"""
    return db.query(models.Category).filter(models.Category.id == category_id).first()

def get_category_with_products(db: Session, category_id: int):
    """Get category along with its products"""
    return db.query(models.Category).options(
        joinedload(models.Category.products)
    ).filter(models.Category.id == category_id).first()


# Updated functions for Products
def get_products_with_category(db: Session, skip: int = 0, limit: int = 10):
    """Get products with category information"""
    return db.query(models.Product).options(
        joinedload(models.Product.category)
    ).offset(skip).limit(limit).all()

def get_products_by_category(db: Session, category_id: int):
    """Get products of a specific category"""
    return db.query(models.Product).filter(
        models.Product.category_id == category_id
    ).all()
