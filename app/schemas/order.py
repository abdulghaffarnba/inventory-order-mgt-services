from typing import List
from pydantic import BaseModel, Field

from app.models.orders import OrderStatus


class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int = Field(gt=0)


class OrderCreate(BaseModel):
    items: List[OrderItemCreate]


class OrderItemResponse(BaseModel):
    product_id: int
    quantity: int
    price_at_time: float

    class Config:
        from_attributes = True


class OrderResponse(BaseModel):
    id: int
    status: OrderStatus
    items: List[OrderItemResponse]

    class Config:
        from_attributes = True


class OrderStatusUpdate(BaseModel):
    status: OrderStatus
