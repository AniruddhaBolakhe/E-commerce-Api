from fastapi import APIRouter, HTTPException
from schemas import CartAdd
from crud import *

router = APIRouter()

@router.post("/cart/add")
def add_cart(item: CartAdd):

    product = get_product(item.product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    add_to_cart(item.user_id, item.product_id, item.quantity)
    return {"message": "Added to cart"}


@router.delete("/cart/remove/{id}")
def remove_cart(id: int):
    remove_from_cart(id)
    return {"message": "Item removed"}