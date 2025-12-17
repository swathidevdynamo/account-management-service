# ---- Base docker image -----
FROM python:3.12-slim

# --- Environment variables -----
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV UV_SYSTEM_PYTHON=1

# ---- Set working directory -----
WORKDIR /app

# ----- Install system dependencies ------
RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc curl \
    && rm -rf /var/lib/apt/lists/*

# ----- Install uv -----
RUN curl -LsSf https://astral.sh/uv/install.sh | sh

# Add uv to PATH
ENV PATH="/root/.local/bin:${PATH}"

# ----- Copy dependency files first (for Docker cache) -----
COPY pyproject.toml uv.lock* ./

# ----- Copy application code ----
COPY . .

# ---- Install dependencies -----
RUN uv sync --frozen

# ------ Expose port -------
EXPOSE 8077

# ------ Run FASTAPI with Uvicorn ------
CMD ["uv", "run", "uvicorn", "account_management_service.main:app", "--host", "0.0.0.0", "--port", "8077"]



