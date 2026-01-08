from datetime import datetime
from pydantic import BaseModel, EmailStr, Field


class ProductBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255)
    description: str | None = Field(None, max_length=1000)
    price: float = Field(..., gt=0)
    stock: int = Field(default=0, ge=0)


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: str | None = Field(None, min_length=1, max_length=255)
    description: str | None = Field(None, max_length=1000)
    price: float | None = Field(None, gt=0)
    stock: int | None = Field(None, ge=0)


class Product(ProductBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True


class OrderBase(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)
    customer_name: str = Field(..., min_length=1, max_length=255)
    customer_email: EmailStr


class OrderCreate(OrderBase):
    pass


class OrderUpdate(BaseModel):
    quantity: int | None = Field(None, gt=0)
    status: str | None = Field(None, max_length=50)


class Order(OrderBase):
    id: int
    total_price: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True


class OrderWithProduct(Order):
    product: Product
