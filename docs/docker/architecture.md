
# Архітектура Docker-інфраструктури Flowery

## 1. Загальна схема

Проєкт Flowery складається з Flask-застосунку, Nginx та SQLite бази даних. Усі компоненти працюють у Docker Compose.

```mermaid
graph LR
    U[Браузер] -->|порт 80| N[Nginx]
    N -->|Статичні файли| S[static/]
    N -->|proxy_pass :5000| F[Flask]
    F --> V[(Volume sqlite_data)]
    H[Docker Health Check] -.->|/health| F
```

## 2. Компоненти системи

### Nginx
- Приймає HTTP-запити на порті 80.
- Обслуговує статичні файли з каталогу `/app/static/`.
- Перенаправляє інші запити до Flask через `web:5000`.
- Використовується як зворотний проксі (reverse proxy).

### Flask
- Основний вебзастосунок Flowery.
- Обробляє HTTP-запити та REST API.
- Працює на порту 5000 всередині Docker-мережі.
- Має endpoint `/health` для перевірки працездатності.

### SQLite
- Зберігає дані застосунку у файлі `database.db`.
- Файл розміщується в `/app/data/`.
- Для збереження даних використовується Docker named volume `sqlite_data`.

## 3. Взаємодія компонентів

1. Користувач відкриває сайт через порт 80.
2. Nginx отримує HTTP-запит.
3. Якщо запит стосується `/static/`, Nginx повертає статичний файл.
4. Інші запити передаються Flask-застосунку.
5. Flask обробляє запит і за потреби звертається до SQLite.
6. Docker Health Check перевіряє доступність endpoint `/health`.

## 4. Production-конфігурація

Production-режим запускається командою:

```bash
docker compose -f compose.yaml -f compose.prod.yaml up -d --build
```

У production:
- Зовні доступний тільки Nginx через порт 80.
- Flask доступний лише всередині Docker-мережі.
- Nginx та Flask мають політику перезапуску.
- Для контейнерів налаштовано обмеження розміру логів.
- SQLite зберігається в окремому Docker volume.
