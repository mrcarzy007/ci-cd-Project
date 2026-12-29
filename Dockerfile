FROM python:3.12 AS builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt
FROM python:3.12 AS runner 
WORKDIR /app
RUN useradd -m -u 10001 appuser
COPY --from=builder /install /usr/local
COPY --chown=appuser:appuser . .
USER 10001
EXPOSE 5000
CMD ["python", "app.py"]
    