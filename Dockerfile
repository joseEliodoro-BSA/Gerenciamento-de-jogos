FROM python:3.12.0-slim

WORKDIR /fastapi-redis

COPY requirements.txt Dockerfile /fastapi-redis
COPY app /fastapi-redis/app


RUN pip install --no-cache-dir -r requirements.txt

WORKDIR /fastapi-redis

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
