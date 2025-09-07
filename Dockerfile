# ===== 1. Build stage =====
FROM python:3.11-slim AS builder

WORKDIR /app

# Кэшируем зависимости
COPY requirements.txt .
RUN pip install --prefix=/install --no-cache-dir -r requirements.txt

# Копируем проект
COPY main.py wait-for-it.sh /app/
COPY *.json /app/

# Делаем wait-for-it исполняемым
RUN chmod +x wait-for-it.sh

# ===== 2. Runtime stage =====
FROM python:3.11-slim

# Создаём non-root пользователя
RUN groupadd -r appuser && useradd -r -g appuser appuser

WORKDIR /app

# Копируем зависимости из билд-стадии
COPY --from=builder /install /usr/local
# Копируем код
COPY --from=builder /app /app

# Меняем владельца на appuser
RUN chown -R appuser:appuser /app

# Переключаемся на non-root
USER appuser

EXPOSE 2023

# Запуск FastAPI через wait-for-it.sh для Postgres
CMD ["./wait-for-it.sh", "service-py-postgres:5432", "--", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "2023"]

