import enum
from datetime import datetime
from sqlalchemy import Column, Integer, DateTime, Enum
from sqlalchemy.orm import relationship

from app.database import Base

class OrderStatus(str, enum.Enum):
    pending = "Pending"
    shipped = "Shipped"
    cancelled = "Cancelled"

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    status = Column(Enum(OrderStatus), default=OrderStatus.pending)

    items = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")
