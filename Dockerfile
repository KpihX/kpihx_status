# ---- Base Stage ----
FROM python:3.12-slim AS base
ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1
WORKDIR /app

RUN pip install --no-cache-dir uv

# ---- Builder Stage ----
FROM base AS builder

# Copier les fichiers de config
COPY pyproject.toml uv.lock README.md ./

# Copier le code source AVANT installation
COPY src ./src

# Installer les dépendances + ton package dans le système
RUN uv pip install --system .

# ---- Final Stage ----
FROM base AS final

COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY --from=builder /usr/local/bin/kpihx-status /usr/local/bin/kpihx-status

EXPOSE 9000
CMD ["kpihx-status"]
