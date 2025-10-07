from pydantic import BaseModel

class UserBase(BaseModel):
    email: str

class UserCreate(UserBase):
    password: str

class UserOut(UserBase):
    id: int
    class Config:
        from_attributes = True

class ProductBase(BaseModel):
    name: str
    price: float
    category: str

class ProductOut(ProductBase):
    id: int
    class Config:
        from_attributes = True

class ShoppingListCreate(BaseModel):
    name: str
    items: str

class AlertCreate(BaseModel):
    product_id: int
    target_price: float
