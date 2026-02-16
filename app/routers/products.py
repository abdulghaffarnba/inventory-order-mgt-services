from typing import List

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError, SQLAlchemyError

from app.database import get_db
from app.schemas.product import (
    ProductCreate, 
    ProductResponse
)
from app.services.product_service import (
    create_product, 
    list_products
)

from app.utils.logger import get_logger

logger = get_logger(__name__)
router = APIRouter(prefix="/products", tags=["Products"])

# Endpoint to create a new product
@router.post("", response_model=ProductResponse, status_code=201)
def create_new_product(
    payload: ProductCreate,
    db: Session = Depends(get_db),
):
    try:
        product = create_product(db, payload)

        if not product:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Unable to create product",
            )

        return product

    except IntegrityError:
        db.rollback()
        logger.warning("Duplicate product creation attempt")
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Product with the same name already exists",
        )

    except ValueError as ve:
        logger.warning(f"Validation error: {str(ve)}")
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(ve),
        )

    except SQLAlchemyError as e:
        db.rollback()
        logger.exception("Database error while creating product")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error occurred",
        )

    except Exception:
        logger.exception("Unexpected error while creating product")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal Server Error",
        )

# Endpoint to get all products
@router.get("", response_model=List[ProductResponse])
def get_products(
    skip: int = Query(0, ge=0), # pagination
    limit: int = Query(10, ge=1, le=100), # pagination
    db: Session = Depends(get_db),
):
    try:
        products = list_products(db, skip, limit)
        return products

    except SQLAlchemyError:
        logger.exception("Database error while listing products")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Database error occurred",
        )

    except Exception:
        logger.exception("Unexpected error while listing products")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal Server Error",
        )