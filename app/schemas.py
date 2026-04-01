from pydantic import BaseModel, EmailStr, Field

# AUTH
class UserRegister(BaseModel):
    username: str = Field(min_length=3, max_length=20)
    email: EmailStr
    password: str = Field(min_length=6)

class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=6)

# CATEGORY
class Category(BaseModel):
    name: str = Field(min_length=2)

# PRODUCT
class Product(BaseModel):
    name: str = Field(min_length=2)
    description: str = Field(min_length=5)
    price: float = Field(gt=0)  
    stock: int = Field(ge=0)     
    category_id: int = Field(gt=0)

# CART
class CartAdd(BaseModel):
    user_id: int = Field(gt=0)
    product_id: int = Field(gt=0)
    quantity: int = Field(gt=0)  