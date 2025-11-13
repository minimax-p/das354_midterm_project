<<<<<<< HEAD
# Build stage
FROM python:3.10.19-slim AS build

# Copy uv from the official image
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

WORKDIR /app

# Environment variables for optimization
ENV UV_COMPILE_BYTECODE=1 UV_LINK_MODE=copy

# Copy requirements and install dependencies
COPY requirements.txt .
RUN --mount=type=cache,target=/root/.cache/uv \
    uv pip install --system -r requirements.txt

# Runtime stage
FROM python:3.10.19-slim

WORKDIR /app

# Copy installed packages from build stage
COPY --from=build /usr/local/lib/python3.10/site-packages /usr/local/lib/python3.10/site-packages
COPY --from=build /usr/local/bin /usr/local/bin

# Copy application code
=======
FROM python:3.10.19

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

>>>>>>> c7a86e1 (Retry because I forgot to take screenshots)
COPY . .

EXPOSE 5000
CMD ["python3", "app.py"]
<<<<<<< HEAD

=======
>>>>>>> c7a86e1 (Retry because I forgot to take screenshots)
