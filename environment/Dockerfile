# Pinned by digest for a reproducible build (python:3.13-slim, linux/amd64+arm64 index).
FROM python:3.13-slim@sha256:eb43ff125d8d58d7449dcba7d336c23bcac412f526d861db493b9994d8010280

# Test tooling for the verifier (runs in this same container in shared mode).
# Pinned so verification is reproducible and works with no network access.
RUN pip install --no-cache-dir pytest==8.4.1 pytest-json-ctrf==0.3.5

WORKDIR /app

# Only the task input is baked in. The reference solution is NOT copied here.
COPY access.log /app/access.log
