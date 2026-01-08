# Products & Orders API

FastAPI application for managing products and orders with MSSQL database.

## Features

- Product management (CRUD operations)
- Order management (CRUD operations)
- Automatic inventory tracking
- MSSQL database integration
- Input validation with Pydantic
- Structured logging with Loguru
- Interactive API documentation (Swagger UI)

## Prerequisites

- Python 3.13+
- MSSQL Server running on localhost:1433
- uv package manager

## Setup

1. Install dependencies:
```bash
uv sync
```

2. Configure environment variables in `.env`:
```env
DB_HOST=localhost
DB_PORT=1433
DB_USER=sa
DB_PASSWORD=Super-S3cr3t
DB_NAME=products_orders_db
```

3. Ensure MSSQL server is running and create the database:
```sql
CREATE DATABASE products_orders_db;
```

## Running the Application

Start the FastAPI server:
```bash
uv run python main.py
```

Or directly with uvicorn:
```bash
uv run uvicorn app.api:app --reload
```

The API will be available at:
- API: http://localhost:8000
- Interactive docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Running with Docker

### Optimized Image
The Docker image has been optimized from 1.8GB to **599MB** (67% reduction) using multi-stage builds and production dependencies only.

Build the Docker image:
```bash
docker build -t products-orders-api .
```

Run the container:
```bash
docker run -p 8000:8000 \
  -e DB_HOST=host.docker.internal \
  -e DB_PORT=1433 \
  -e DB_USER=sa \
  -e DB_PASSWORD=Super-S3cr3t \
  -e DB_NAME=products_orders_db \
  products-orders-api
```

Note: When running in Docker, use `host.docker.internal` instead of `localhost` to connect to services on your host machine.

### Docker Optimizations

**Quick Stats:**
| Version | Size | Reduction | Best For |
|---------|------|-----------|----------|
| Alpine ⭐ | **131MB** | **93%** | Production (recommended) |
| Slim | 260MB | 86% | Standard deployment |
| Optimized | 599MB | 67% | Ubuntu requirement |
| Unoptimized | 1.8GB | baseline | Development |

**Build any version:**
```bash
# Alpine (recommended for production)
docker build -f Dockerfile.alpine -t products-orders-api:alpine .

# Python slim (good balance)
docker build -f Dockerfile.slim -t products-orders-api:slim .

# Optimized Ubuntu (if Ubuntu required)
docker build -t products-orders-api .

# Unoptimized (development)
docker build -f Dockerfile.unoptimized -t products-orders-api:unoptimized .
```

**Documentation:**
- [QUICK_REFERENCE.md](QUICK_REFERENCE.md) - Quick reference guide and decision matrix
- [OPTIMIZATION_RESEARCH.md](OPTIMIZATION_RESEARCH.md) - Comprehensive research, testing results, and strategies
- [DOCKER_OPTIMIZATIONS.md](DOCKER_OPTIMIZATIONS.md) - Initial optimization techniques

### Available Dockerfiles
- `Dockerfile.alpine` - **Alpine Linux image (131MB)** ⭐ Recommended
- `Dockerfile.slim` - Python slim image (260MB)
- `Dockerfile` - Optimized Ubuntu image (599MB)
- `Dockerfile.ultra` - Ultra-optimized Alpine (213MB) - experimental
- `Dockerfile.unoptimized` - Original unoptimized (1.8GB) for comparison

## API Endpoints

### Products

- `POST /products/` - Create a new product
- `GET /products/` - List all products
- `GET /products/{product_id}` - Get a specific product
- `PUT /products/{product_id}` - Update a product
- `DELETE /products/{product_id}` - Delete a product

### Orders

- `POST /orders/` - Create a new order
- `GET /orders/` - List all orders
- `GET /orders/{order_id}` - Get a specific order
- `PUT /orders/{order_id}` - Update an order
- `DELETE /orders/{order_id}` - Delete an order

## Example Usage

### Create a Product
```bash
curl -X POST "http://localhost:8000/products/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Laptop",
    "description": "High-performance laptop",
    "price": 1299.99,
    "stock": 50
  }'
```

### Create an Order
```bash
curl -X POST "http://localhost:8000/orders/" \
  -H "Content-Type: application/json" \
  -d '{
    "product_id": 1,
    "quantity": 2,
    "customer_name": "John Doe",
    "customer_email": "john@example.com"
  }'
```

## Development

### Pre-commit Hooks

The project uses pre-commit hooks for code quality:
- Ruff formatter and linter
- Pyrefly type checker

Install hooks:
```bash
uv run pre-commit install
```

Run manually:
```bash
uv run pre-commit run --all-files
```

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── api.py          # FastAPI application and routes
│   ├── crud.py         # Database operations
│   ├── database.py     # Database connection
│   ├── models.py       # SQLAlchemy models
│   └── schemas.py      # Pydantic schemas
├── main.py             # Application entry point
├── Dockerfile          # Docker image definition
├── .dockerignore       # Docker build exclusions
├── .env                # Environment variables
└── pyproject.toml      # Project dependencies
```
