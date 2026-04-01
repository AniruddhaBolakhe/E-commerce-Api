from fastapi import APIRouter, HTTPException
from schemas import Product
from crud import *

router = APIRouter()

@router.post("/products")
def add_product(product: Product):
    create_product(product.name, product.description, product.price, product.stock, product.category_id)
    return {"message": "Product added"}

@router.get("/products")
def get_all_products():
    return get_products()

@router.get("/products/{id}")
def get_single_product(id: int):
    product = get_product(id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.put("/products/{id}")
def update_single_product(id: int, product: Product):
    update_product(id, product.name, product.description, product.price, product.stock, product.category_id)
    return {"message": "Product updated"}

@router.delete("/products/{id}")
def delete_single_product(id: int):
    delete_product(id)
    return {"message": "Product deleted"}