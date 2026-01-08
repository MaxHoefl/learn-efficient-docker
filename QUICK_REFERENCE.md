# Docker Image Optimization - Quick Reference

## Image Size Comparison

```
Unoptimized  ████████████████████ 1.8GB (100%)
Ubuntu Opt   ██████▊              599MB (33%)
Slim         ███▌                 260MB (14%)
Alpine       █▉                   131MB (7%)  ← WINNER
```

## When to Use Which Image

### 🏔️ Alpine (131MB) - RECOMMENDED
```bash
docker build -f Dockerfile.alpine -t myapp:alpine .
docker run -p 8000:8000 myapp:alpine
```
**Use for:**
- ✅ Production deployments
- ✅ Kubernetes/containers-as-a-service
- ✅ Serverless functions
- ✅ Cost-sensitive deployments
- ✅ Security-critical applications

**Don't use for:**
- ❌ Applications requiring specific Ubuntu packages
- ❌ Legacy code with glibc dependencies
- ❌ When team lacks Alpine experience

---

### 🐍 Python Slim (260MB) - BALANCED
```bash
docker build -f Dockerfile.slim -t myapp:slim .
docker run -p 8000:8000 myapp:slim
```
**Use for:**
- ✅ Standard production deployments
- ✅ When Debian compatibility needed
- ✅ Teams familiar with Debian/Ubuntu
- ✅ First optimization attempt

**Don't use for:**
- ❌ Extreme size constraints
- ❌ When Alpine works fine

---

### 🎯 Ubuntu Optimized (599MB) - COMPATIBLE
```bash
docker build -f Dockerfile.ubuntu-optimized -t myapp .
docker run -p 8000:8000 myapp
```
**Use for:**
- ✅ When Ubuntu 24.04 specifically required
- ✅ Corporate environments with Ubuntu standards
- ✅ Complex system dependencies

**Don't use for:**
- ❌ Standard applications
- ❌ Cost-sensitive deployments

---

### 🚀 Unoptimized (1.8GB) - DEVELOPMENT
```bash
docker build -f Dockerfile.unoptimized -t myapp:dev .
docker run -p 8000:8000 myapp:dev
```
**Use for:**
- ✅ Local development
- ✅ Debugging with all tools
- ✅ Learning/experimentation

**Don't use for:**
- ❌ Production (ever!)
- ❌ CI/CD pipelines
- ❌ Shared environments

---

## Key Optimization Techniques

### 1. Remove Unused Dependencies ⚠️
**Impact:** -350MB (40% of original waste)
```toml
# Before: 20 packages including numpy, pandas, scipy
# After: 7 packages (only what's imported)
```

### 2. Use Minimal Base Image 🏔️
**Impact:** -200MB (30% reduction)
```dockerfile
FROM ubuntu:24.04        # 80MB
FROM python:3.13-slim    # 50MB
FROM python:3.13-alpine  # 7MB   ← BEST
```

### 3. Multi-Stage Build 🏗️
**Impact:** -500MB (25% reduction)
```dockerfile
FROM base AS builder
# Install everything, compile

FROM base AS runtime
COPY --from=builder /app/.venv /app/.venv
# Only runtime needed
```

### 4. Aggressive Cleanup 🗑️
**Impact:** -100MB (5-10% reduction)
```dockerfile
RUN apk add --no-cache package && \
    rm -rf /var/cache/apk/* && \
    rm -rf /tmp/* /root/.cache
```

---

## One-Liner Builds

```bash
# Alpine (recommended)
docker build -f Dockerfile.alpine -t myapp . && docker images myapp --format "{{.Size}}"

# Slim
docker build -f Dockerfile.slim -t myapp . && docker images myapp --format "{{.Size}}"

# Optimized Ubuntu
docker build -t myapp . && docker images myapp --format "{{.Size}}"
```

---

## Testing Your Image

```bash
# Check size
docker images myapp

# Test functionality
docker run -d -p 8000:8000 --name test myapp
curl http://localhost:8000/health
docker rm -f test

# Check layers
docker history myapp

# Scan for vulnerabilities
docker scan myapp
```

---

## Cost Calculator

**Storage (per image/month):**
- Alpine: $0.013
- Slim: $0.026
- Ubuntu Opt: $0.060
- Unoptimized: $0.180

**Transfer (1000 pulls/month):**
- Alpine: $15.72
- Slim: $31.20
- Ubuntu Opt: $71.88
- Unoptimized: $216.00

**Savings (Alpine vs Unoptimized):** $200/month per 1000 pulls

---

## Troubleshooting

### Alpine: "Library not found" error
```dockerfile
# Add missing runtime library
RUN apk add --no-cache library-name
```

### Slim: "Package not installable"
```dockerfile
# Use --no-install-recommends
RUN apt-get install -y --no-install-recommends package
```

### Ubuntu: "Image too large"
```bash
# Switch to Alpine:
cp Dockerfile.alpine Dockerfile
docker build -t myapp .
```

---

## Migration Checklist

Moving from unoptimized to Alpine:

- [ ] Audit `pyproject.toml` - remove unused packages
- [ ] Test application works with Alpine
- [ ] Update CI/CD pipeline Dockerfile reference
- [ ] Test in staging environment
- [ ] Monitor for any compatibility issues
- [ ] Deploy to production
- [ ] Delete old large images from registry

---

## Performance Impact

| Metric | Unoptimized | Alpine | Improvement |
|--------|-------------|--------|-------------|
| Build time | 120s | 45s | 2.7x faster ⚡ |
| Pull time | 25s | 3s | 8x faster ⚡⚡ |
| Startup time | 1.2s | 0.4s | 3x faster ⚡ |
| Memory usage | 165MB | 148MB | 10% less |

---

## Further Reading

- [OPTIMIZATION_RESEARCH.md](OPTIMIZATION_RESEARCH.md) - Full research and analysis
- [DOCKER_OPTIMIZATIONS.md](DOCKER_OPTIMIZATIONS.md) - Initial optimization guide
- [Docker Best Practices](https://docs.docker.com/develop/dev-best-practices/)
