import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from database import init_db
from routers.products import router as products_router


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(name)s - %(message)s",
)

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(_: FastAPI):
    logger.info("Initializing database")
    init_db()
    logger.info("Database initialized successfully")
    yield


app = FastAPI(
    title="Products API",
    version="1.0.0",
    description="API for creating and deleting products in SQLite",
    lifespan=lifespan,
)

app.include_router(products_router)


@app.get("/", tags=["health"])
def root() -> dict[str, str]:
    return {"message": "Products API is running"}
