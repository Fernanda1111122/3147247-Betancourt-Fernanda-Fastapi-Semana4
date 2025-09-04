from fastapi import FastAPI, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from typing import List

import models, schemas, crud
from database import engine, get_db

# Create all tables in the database (including new ones)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Products API with Categories",
    description="API for products, users, posts and categories using FastAPI and SQLAlchemy",
    version="1.1.0"
)

@app.get("/")
def read_root():
    return {"message": "FastAPI with SQLAlchemy is running!"}

# --- CATEGORIES ---

@app.post("/categories/", response_model=schemas.Category)
def create_category(category: schemas.CategoryCreate, db: Session = Depends(get_db)):
    return crud.create_category(db=db, category=category)

@app.get("/categories/", response_model=List[schemas.Category])
def list_categories(db: Session = Depends(get_db)):
    return crud.get_categories(db)

@app.get("/categories/{category_id}", response_model=schemas.CategoryWithProducts)
def get_category(category_id: int, db: Session = Depends(get_db)):
    category = crud.get_category_with_products(db, category_id=category_id)
    if category is None:
        raise HTTPException(status_code=404, detail="Category not found")
    return category

# --- PRODUCTS ---

@app.post("/products/", response_model=schemas.Product)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    return crud.create_product(db=db, product=product)

@app.get("/products/", response_model=List[schemas.ProductWithCategory])
def list_products_with_category(
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    return crud.get_products_with_category(db, skip=skip, limit=limit)

@app.get("/products/search/")
def search_products(q: str = Query(..., min_length=1), db: Session = Depends(get_db)):
    products = crud.search_products(db, search=q)
    return {
        "search": q,
        "products": products,
        "total": len(products)
    }

@app.get("/products/{product_id}", response_model=schemas.Product)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = crud.get_product(db, product_id=product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@app.patch("/products/{product_id}", response_model=schemas.Product)
def update_product(
    product_id: int,
    product: schemas.ProductUpdate,
    db: Session = Depends(get_db)
):
    db_product = crud.update_product(db, product_id=product_id, product_update=product)
    if db_product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return db_product

@app.delete("/products/{product_id}")
def delete_product(product_id: int, db: Session = Depends(get_db)):
    product = crud.delete_product(db, product_id=product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return {"message": f"Product {product_id} deleted successfully"}

@app.get("/categories/{category_id}/products/")
def products_by_category(category_id: int, db: Session = Depends(get_db)):
    products = crud.get_products_by_category(db, category_id=category_id)
    return {
        "category_id": category_id,
        "products": products,
        "total": len(products)
    }

@app.get("/products/stats/summary")
def products_summary_stats(db: Session = Depends(get_db)):
    total = crud.count_products(db)
    products = crud.get_products(db, limit=total)

    if not products:
        return {"total": 0, "average_price": 0, "max_price": 0, "min_price": 0}

    prices = [p.price for p in products]
    return {
        "total": total,
        "average_price": sum(prices) / len(prices),
        "max_price": max(prices),
        "min_price": min(prices)
    }

# --- You can add users, posts, and other similar endpoints here ---
