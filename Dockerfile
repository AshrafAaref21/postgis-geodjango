FROM ghcr.io/astral-sh/uv:0.13.9 AS uv
FROM python:3.13-slim-trixie

ENV PATH="/opt/venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    UV_PROJECT_ENVIRONMENT=/opt/venv

RUN apt-get update \
    && apt-get install -y --no-install-recommends binutils gdal-bin \
    && find /var/lib/apt/lists -maxdepth 1 -type f -delete

COPY --from=uv /uv /usr/local/bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock .python-version ./
RUN uv sync --locked --no-dev --no-install-project --python /usr/local/bin/python

COPY app/ ./
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]
