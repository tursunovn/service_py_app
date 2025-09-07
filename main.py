from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
import psycopg2
import redis
from prometheus_fastapi_instrumentator import Instrumentator

# ---------------------------
# Конфигурация окружения
# ---------------------------
POSTGRES_HOST = os.getenv("POSTGRES_HOST", "localhost")
POSTGRES_PORT = int(os.getenv("POSTGRES_PORT", 5432))
POSTGRES_DB = os.getenv("POSTGRES_DB", "testdb")
POSTGRES_USER = os.getenv("POSTGRES_USER", "postgres")
POSTGRES_PASSWORD = os.getenv("POSTGRES_PASSWORD", "postgres")

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", 6379))

# ---------------------------
# Подключение к PostgreSQL
# ---------------------------
conn = psycopg2.connect(
    host=POSTGRES_HOST,
    port=POSTGRES_PORT,
    dbname=POSTGRES_DB,
    user=POSTGRES_USER,
    password=POSTGRES_PASSWORD
)
conn.autocommit = True
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT NOT NULL
);
""")

# ---------------------------
# Подключение к Redis
# ---------------------------
r = redis.Redis(host=REDIS_HOST, port=REDIS_PORT, decode_responses=True)

# ---------------------------
# FastAPI
# ---------------------------
app = FastAPI(title="Service Py")

# ---------------------------
# Метрики Prometheus
# ---------------------------
Instrumentator().instrument(app).expose(app)

# ---------------------------
# Модели
# ---------------------------
class User(BaseModel):
    name: str
    email: str

# ---------------------------
# Эндпоинты
# ---------------------------
@app.get("/ping")
async def ping():
    return {"status": "ok"}

@app.get("/users")
async def get_users():
    cursor.execute("SELECT id, name, email FROM users ORDER BY id")
    users = [{"id": row[0], "name": row[1], "email": row[2]} for row in cursor.fetchall()]
    return users

@app.post("/users")
async def create_user(user: User):
    cursor.execute(
        "INSERT INTO users (name, email) VALUES (%s, %s) RETURNING id",
        (user.name, user.email)
    )
    user_id = cursor.fetchone()[0]
    return {"id": user_id, "name": user.name, "email": user.email}

@app.get("/cache/{key}")
async def get_cache(key: str):
    value = r.get(key)
    if value is None:
        raise HTTPException(status_code=404, detail="Key not found")
    return {"key": key, "value": value}

@app.post("/cache")
async def set_cache(data: dict):
    key = data.get("key")
    value = data.get("value")
    if not key or not value:
        raise HTTPException(status_code=400, detail="Missing key or value")
    r.set(key, value)
    return {"result": "ok"}

# ---------------------------
# Запуск uvicorn
# ---------------------------
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=2023)

