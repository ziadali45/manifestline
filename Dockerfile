FROM python:3.12-slim

WORKDIR /app
COPY pyproject.toml README.md ./
COPY src ./src
RUN pip install --no-cache-dir . \
    && useradd --create-home manifestline \
    && mkdir -p /data && chown manifestline:manifestline /data
USER manifestline
VOLUME ["/data"]
ENTRYPOINT ["manifestline"]
CMD ["--db", "/data/manifestline.db", "health"]
