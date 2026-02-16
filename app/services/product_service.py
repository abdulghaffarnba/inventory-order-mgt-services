from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app.models.products import Product
from app.schemas.product import ProductCreate


def create_product(db: Session, payload: ProductCreate) -> Product:

    # Business-level validation
    if payload.price <= 0:
        raise ValueError("Price must be greater than zero")

    if payload.stock_quantity < 0:
        raise ValueError("Stock quantity cannot be negative")

    existing = (
        db.query(Product)
        .filter(Product.name == payload.name)
        .first()
    )

    if existing:
        raise IntegrityError("Duplicate product", None, None)

    product = Product(
        name=payload.name.strip(),
        price=payload.price,
        stock_quantity=payload.stock_quantity,
    )

    db.add(product)
    db.commit()
    db.refresh(product)

    return product


def list_products(db: Session, skip: int, limit: int):
    return (
        db.query(Product)
        .offset(skip)
        .limit(limit)
        .all()
    )
