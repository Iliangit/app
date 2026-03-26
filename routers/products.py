import logging

from fastapi import APIRouter, Depends, Path, status
from sqlalchemy.orm import Session

from database import get_db
from schemas import ProductCreate, ProductDeleteResponse, ProductResponse
from services.products import create_product, delete_product


logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api/v1/products", tags=["products"])


@router.post(
    "",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Create a product",
)
def create_product_endpoint(
    product_in: ProductCreate,
    db: Session = Depends(get_db),
) -> ProductResponse:
    logger.info("Received request to create product with name='%s'", product_in.name)
    product = create_product(db=db, product_in=product_in)
    return ProductResponse.model_validate(product)


@router.delete(
    "/{product_id}",
    response_model=ProductDeleteResponse,
    status_code=status.HTTP_200_OK,
    summary="Delete a product by id",
)
def delete_product_endpoint(
    product_id: int = Path(..., gt=0, description="Positive product identifier"),
    db: Session = Depends(get_db),
) -> ProductDeleteResponse:
    logger.info("Received request to delete product with id=%s", product_id)
    result = delete_product(db=db, product_id=product_id)
    return ProductDeleteResponse(**result)
