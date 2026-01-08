# Strategy 2: Alpine Linux + Minimal Dependencies
# Alpine is the smallest base image available

FROM python:3.13-alpine AS builder

ENV PYTHONUNBUFFERED=1

# Install build dependencies for Alpine
RUN apk add --no-cache \
    gcc \
    musl-dev \
    postgresql-dev \
    linux-headers \
    freetds-dev \
    unixodbc-dev \
    curl \
    gnupg

# Install uv
RUN pip install --no-cache-dir uv

WORKDIR /app

# Install minimal dependencies
RUN uv venv && uv pip install \
    fastapi \
    loguru \
    pydantic \
    pymssql \
    python-dotenv \
    sqlalchemy \
    uvicorn

# Final stage
FROM python:3.13-alpine

ENV PYTHONUNBUFFERED=1
ENV PATH="/app/.venv/bin:$PATH"

# Install only runtime dependencies
RUN apk add --no-cache \
    freetds \
    unixodbc \
    libpq

WORKDIR /app

# Copy virtual environment from builder
COPY --from=builder /app/.venv /app/.venv

# Copy application code
COPY app ./app
COPY main.py ./

EXPOSE 8000

CMD ["python", "main.py"]
