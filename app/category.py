from fastapi import APIRouter
from schemas import Category
from crud import create_category, get_categories

router = APIRouter()

@router.post("/categories")
def add_category(category: Category):
    create_category(category.name)
    return {"message": "Category added"}

@router.get("/categories")
def fetch_categories():
    return get_categories()