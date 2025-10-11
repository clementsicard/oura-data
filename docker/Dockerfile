ARG DEV_FLAG="no-dev"

ARG TARGETPLATFORM=linux/amd64
FROM python:3.12-alpine

USER root

ADD pyproject.toml uv.lock ./

RUN pip install --upgrade uv \
    && UV_PROJECT_ENVIRONMENT=/usr/local uv sync --frozen --no-install-project --${DEV_FLAG}

ADD . .

ENV PYTHONPATH="${PYTHONPATH}:src"
