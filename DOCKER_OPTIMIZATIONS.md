# Docker Image Optimization Report

## Summary

Successfully reduced Docker image size from **1.8GB to 599MB** (67% reduction) while maintaining full functionality.

## Size Comparison

| Version | Size | Reduction |
|---------|------|-----------|
| Unoptimized | 1.8GB | - |
| Optimized | 599MB | 67% |

## Optimization Techniques Applied

### 1. Multi-Stage Build
- **Stage 1 (Builder)**: Contains all build dependencies and compiles Python packages
- **Stage 2 (Runtime)**: Fresh Ubuntu base with only runtime dependencies
- **Impact**: Eliminates all build tools, compilers, and dev packages from final image

### 2. Removed Build Dependencies from Runtime
**Eliminated from final image:**
- `python3.13-dev` (only need runtime Python)
- `gcc`, `g++` (C/C++ compilers)
- `software-properties-common`
- `curl`, `gnupg` (purged after use)
- `unixodbc-dev`, `freetds-dev` (dev headers)
- `freetds-bin` (development tools)

**Kept only runtime requirements:**
- `python3.13` (runtime only)
- `msodbcsql18` (ODBC driver)

### 3. Combined RUN Commands
- Merged multiple RUN statements into single layers
- Reduced number of layers from 11 to 6
- Smaller layer overhead and better caching

### 4. Excluded Dev Dependencies
- Used `uv sync --no-dev --frozen` to install only production dependencies
- Excluded from final image:
  - `pytest` and `pytest-mock`
  - `ruff` linter
  - `pyrefly` type checker
  - `pre-commit` hooks
- **Savings**: ~50MB of development tools

### 5. Added `--no-install-recommends` Flag
- Prevents APT from installing suggested/recommended packages
- Keeps only essential dependencies
- **Savings**: ~100MB of unnecessary packages

### 6. Aggressive Cache Cleanup
Cleaned up after every package installation:
```dockerfile
&& rm -rf /var/lib/apt/lists/* \
&& rm -rf /tmp/* \
&& rm -rf /root/.cache
```
- **Savings**: ~200MB of cached package lists and temporary files

### 7. Removed .env File from Image
- Don't bake environment variables into image
- Use `--env-file` or `-e` flags at runtime instead
- Improves security and flexibility

### 8. Auto-Removed Purged Packages
- Used `apt-get purge -y --auto-remove` to remove packages and their dependencies
- Cleaner removal than just `apt-get remove`

### 9. Optimized Virtual Environment Copy
- Copy only the compiled `.venv` directory from builder
- Contains all Python packages without source code or build artifacts
- Direct execution via virtual environment Python

## Build Command

```bash
docker build -t products-orders-api .
```

## What's Still in the Image

### Runtime Components (599MB)
- Ubuntu 24.04 base (~80MB)
- Python 3.13 runtime (~50MB)
- Microsoft ODBC Driver 18 (~20MB)
- Python packages virtual environment (~400MB):
  - NumPy, SciPy, Pandas (scientific computing - large)
  - SQLAlchemy, pymssql (database)
  - FastAPI, Uvicorn (web framework)
  - Pydantic, loguru (utilities)
  - CVXPY optimization library
- System libraries (libc, SSL, systemd components)

## Further Optimization Possibilities

To reduce size even more, consider:

1. **Use Alpine Linux** - Could reduce to ~150-250MB
   - Requires musl compatibility for MSSQL drivers
   - More complex to set up

2. **Remove Heavy Scientific Libraries** - Could save ~350MB
   - Remove NumPy, SciPy, Pandas if not needed
   - Remove CVXPY and optimization solvers

3. **Use Distroless Base** - Could reduce to ~400MB
   - Google's distroless Python images
   - No shell or package manager

4. **Build Wheels Separately** - Additional ~50MB savings
   - Pre-compile wheels in CI/CD
   - Just install wheels in final image

5. **Use python:3.13-slim** Instead of Ubuntu
   - Would be ~200-300MB
   - But requirement was to keep ubuntu:24.04 base

## Security Benefits

The optimized image also improves security:
- Smaller attack surface (no compilers, build tools)
- No dev dependencies that could have vulnerabilities
- No cached package lists with potentially outdated metadata
- Credentials stored externally, not baked into image
