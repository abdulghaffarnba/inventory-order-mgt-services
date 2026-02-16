from sqlalchemy.orm import Session, joinedload
from sqlalchemy import select
from sqlalchemy.exc import SQLAlchemyError
from fastapi import HTTPException

from app.models.orders import Order, OrderStatus
from app.models.products import Product
from app.models.orderitems import OrderItem

def create_order(db: Session, items: list):
    try:
        order = Order(status=OrderStatus.pending)
        db.add(order)
        db.flush()

        for item in items:
            # SELECT FOR UPDATE prevents race conditions
            stmt = (
                select(Product)
                .where(Product.id == item.product_id)
                .with_for_update()
            )

            product = db.execute(stmt).scalar_one_or_none()

            if not product:
                raise HTTPException(status_code=404, detail="Product not found")

            if product.stock_quantity < item.quantity:
                raise HTTPException(status_code=400, detail="Insufficient stock")

            product.stock_quantity -= item.quantity

            order_item = OrderItem(
                order_id=order.id,
                product_id=product.id,
                quantity=item.quantity,
                price_at_time=product.price,
            )

            db.add(order_item)

        db.commit()
        db.refresh(order)

        return order

    except SQLAlchemyError:
        db.rollback()
        raise

def get_order_by_id(db: Session, order_id: int):
    return (
        db.query(Order)
        .options(joinedload(Order.items))
        .filter(Order.id == order_id)
        .first()
    )


def update_order_status(db: Session, order_id: int, new_status):
    order = db.query(Order).filter(Order.id == order_id).first()

    if not order:
        raise HTTPException(status_code=404, detail="Order not found")

    if order.status == OrderStatus.cancelled and new_status == OrderStatus.shipped:
        raise ValueError("Cannot ship a cancelled order")

    if order.status == OrderStatus.shipped and new_status == OrderStatus.pending:
        raise ValueError("Cannot revert shipped order to pending")

    order.status = new_status
    db.commit()
    db.refresh(order)

    return order
