from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from loguru import logger

from app import crud, schemas
from app.database import get_db, init_db

app = FastAPI(
    title="Products & Orders API",
    description="API for managing products and orders with MSSQL database",
    version="1.0.0",
)


@app.on_event("startup")
def startup_event():
    logger.info("Initializing database tables...")
    try:
        init_db()
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")


@app.get("/")
def root():
    return {
        "message": "Products & Orders API",
        "version": "1.0.0",
        "docs": "/docs",
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/products/", response_model=schemas.Product, status_code=201)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    logger.info(f"Creating product: {product.name}")
    return crud.create_product(db=db, product=product)


@app.get("/products/", response_model=list[schemas.Product])
def list_products(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    logger.info(f"Listing products (skip={skip}, limit={limit})")
    return crud.get_products(db=db, skip=skip, limit=limit)


@app.get("/products/{product_id}", response_model=schemas.Product)
def get_product(product_id: int, db: Session = Depends(get_db)):
    logger.info(f"Getting product with id={product_id}")
    db_product = crud.get_product(db=db, product_id=product_id)
    if db_product is None:
        logger.warning(f"Product with id={product_id} not found")
        raise HTTPException(status_code=404, detail="Product not found")
    return db_product


@app.put("/products/{product_id}", response_model=schemas.Product)
def update_product(
    product_id: int,
    product: schemas.ProductUpdate,
    db: Session = Depends(get_db),
):
    logger.info(f"Updating product with id={product_id}")
    db_product = crud.update_product(db=db, product_id=product_id, product=product)
    if db_product is None:
        logger.warning(f"Product with id={product_id} not found")
        raise HTTPException(status_code=404, detail="Product not found")
    return db_product


@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int, db: Session = Depends(get_db)):
    logger.info(f"Deleting product with id={product_id}")
    success = crud.delete_product(db=db, product_id=product_id)
    if not success:
        logger.warning(f"Product with id={product_id} not found")
        raise HTTPException(status_code=404, detail="Product not found")
    return None


@app.post("/orders/", response_model=schemas.Order, status_code=201)
def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
    logger.info(
        f"Creating order for product_id={order.product_id}, quantity={order.quantity}"
    )
    db_order = crud.create_order(db=db, order=order)
    if db_order is None:
        logger.error("Failed to create order: Product not found or insufficient stock")
        raise HTTPException(
            status_code=400,
            detail="Product not found or insufficient stock",
        )
    return db_order


@app.get("/orders/", response_model=list[schemas.Order])
def list_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    logger.info(f"Listing orders (skip={skip}, limit={limit})")
    return crud.get_orders(db=db, skip=skip, limit=limit)


@app.get("/orders/{order_id}", response_model=schemas.OrderWithProduct)
def get_order(order_id: int, db: Session = Depends(get_db)):
    logger.info(f"Getting order with id={order_id}")
    db_order = crud.get_order(db=db, order_id=order_id)
    if db_order is None:
        logger.warning(f"Order with id={order_id} not found")
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order


@app.put("/orders/{order_id}", response_model=schemas.Order)
def update_order(
    order_id: int,
    order: schemas.OrderUpdate,
    db: Session = Depends(get_db),
):
    logger.info(f"Updating order with id={order_id}")
    db_order = crud.update_order(db=db, order_id=order_id, order=order)
    if db_order is None:
        logger.warning(f"Order with id={order_id} not found")
        raise HTTPException(status_code=404, detail="Order not found")
    return db_order


@app.delete("/orders/{order_id}", status_code=204)
def delete_order(order_id: int, db: Session = Depends(get_db)):
    logger.info(f"Deleting order with id={order_id}")
    success = crud.delete_order(db=db, order_id=order_id)
    if not success:
        logger.warning(f"Order with id={order_id} not found")
        raise HTTPException(status_code=404, detail="Order not found")
    return None
