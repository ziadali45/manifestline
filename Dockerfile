FROM python:3.12-slim

RUN pip install --no-cache-dir uv==0.14.0
WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
RUN pip install -e . --frozen --no-dev \
    && useradd --create-home manifestline \
    && mkdir -p /data && chown manifestline:manifestline /data
USER manifestline
VOLUME ["/data"]
ENTRYPOINT ["/app/.venv/bin/manifestline"]
CMD ["--db", "/data/manifestline.db", "health"]
