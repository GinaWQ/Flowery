# ============ Етап 1: збірка залежностей ============
FROM python:3.13-slim AS builder

# Віртуальне середовище, яке потім перенесемо у фінальний образ
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"

# Спершу лише список залежностей: цей шар кешується, поки requirements.txt не змінився
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt


# ============ Етап 2: фінальний образ ============
FROM python:3.13-slim

WORKDIR /app

# Непривілейований користувач і папка для бази з правильним власником
RUN useradd --create-home appuser \
    && mkdir -p /app/data \
    && chown -R appuser:appuser /app/data

# Готове віртуальне середовище з першого етапу
COPY --from=builder /opt/venv /opt/venv

ENV PATH="/opt/venv/bin:$PATH" \
    PYTHONUNBUFFERED=1 \
    DATABASE_PATH=/app/data/database.db \
    FLASK_DEBUG=0

# Код застосунку — після залежностей, щоб зміна коду не перевстановлювала пакети
COPY . .

USER appuser

EXPOSE 5000

# Перевірка здоров'я через Python: у slim-образі немає curl
HEALTHCHECK --interval=30s --timeout=3s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:5000/health')" || exit 1

CMD ["python", "app.py"]