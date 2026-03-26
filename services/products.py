import logging

from fastapi import HTTPException, status
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session

from models import Product
from schemas import ProductCreate


logger = logging.getLogger(__name__)


def create_product(db: Session, product_in: ProductCreate) -> Product:
    product = Product(
        name=product_in.name,
        price=product_in.price,
        description=product_in.description,
    )

    try:
        db.add(product)
        db.commit()
        db.refresh(product)
        logger.info("Product created successfully with id=%s", product.id)
        return product
    except SQLAlchemyError as exc:
        db.rollback()
        logger.exception("Database error while creating product")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error",
        ) from exc


def delete_product(db: Session, product_id: int) -> dict[str, int | str]:
    try:
        product = db.get(Product, product_id)

        if product is None:
            logger.warning("Product with id=%s not found", product_id)
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Product not found",
            )

        db.delete(product)
        db.commit()
        logger.info("Product deleted successfully with id=%s", product_id)
        return {
            "message": "Product deleted successfully",
            "product_id": product_id,
        }
    except HTTPException:
        db.rollback()
        raise
    except SQLAlchemyError as exc:
        db.rollback()
        logger.exception("Database error while deleting product with id=%s", product_id)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Internal server error",
        ) from exc
