# --- builder stage ---
FROM python:3.13-slim AS builder

ENV POETRY_VERSION=2.3.1 \
    POETRY_NO_INTERACTION=1 \
    POETRY_VIRTUALENVS_CREATE=false

WORKDIR /app

# System deps for building wheels (keep minimal)
RUN apt-get update \
    && apt-get install -y --no-install-recommends curl build-essential \
    && rm -rf /var/lib/apt/lists/*

# Install Poetry
RUN curl -sSL https://install.python-poetry.org | python3 - \
    && ln -s /root/.local/bin/poetry /usr/local/bin/poetry

# Copy only dependency files first for better layer caching
COPY pyproject.toml poetry.lock ./

# Install only main (runtime) dependencies
RUN poetry install --only main --no-root

# Copy application code
COPY src ./src


# --- runtime stage ---
FROM python:3.13-slim AS runtime


WORKDIR /app


# Copy installed packages AND executables
COPY --from=builder /usr/local/lib/python3.13/site-packages /usr/local/lib/python3.13/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin
COPY --from=builder /app/src ./src


EXPOSE 8000


# Run via uvicorn (no "poetry run" in final CMD)
CMD ["uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]