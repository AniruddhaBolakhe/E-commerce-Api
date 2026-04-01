from fastapi import FastAPI
import models

from auth import router as auth_router
from product import router as product_router
from category import router as category_router
from cart import router as cart_router
from order import router as order_router

app = FastAPI(title="E-Commerce API")

app.include_router(auth_router, tags=["Auth"])
app.include_router(product_router, tags=["Products"])
app.include_router(category_router, tags=["Categories"])
app.include_router(cart_router, tags=["Cart"])
app.include_router(order_router, tags=["Orders"])

@app.get("/")
def root():
    return {"message": "E-Commerce API is running!"}