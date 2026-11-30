# 🌸 Flowery — вебсайт квіткового магазину

Лабораторна робота №3. Базовий вебпроєкт на Flask + Tailwind CSS.

## Команда
- GinaWQ — каркас проєкту, меню, головна сторінка
- Daria09876564321 — сторінки «Про нас» і «Каталог»
- alina2010polezniuk-blip — сторінки «Доставка» і «Контакти»

## Запуск проєкту
1. Клонувати репозиторій: `git clone https://github.com/GinaWQ/Flowery.git`
2. Створити віртуальне середовище: `python -m venv .venv`
3. Активувати його:
   - Windows: `.venv\Scripts\activate`
   - macOS / Linux: `source .venv/bin/activate`
4. Встановити залежності: `pip install -r requirements.txt`
5. Запустити: `python app.py`
6. Відкрити в браузері: http://127.0.0.1:5000
## Запуск у Docker

### Вимоги
- Docker Desktop (з Docker Compose 2.24.4 або новіше)

### Швидкий старт
```bash
git clone https://github.com/GinaWQ/Flowery.git
cd Flowery
cp .env.example .env          # і замініть значення у .env
docker compose up --build -d
```
Сайт: http://localhost:5000. Перевірка здоров'я: http://localhost:5000/health

### Режими запуску
| Режим | Команда | Адреса |
|---|---|---|
| Звичайний | `docker compose up -d --build` | http://localhost:5000 |
| Розробка | `docker compose -f compose.yaml -f compose.dev.yaml up -d --build` | http://localhost:5000 |
| Продакшн | `docker compose -f compose.yaml -f compose.prod.yaml up -d --build` | http://localhost |

### Змінні середовища
| Змінна | Призначення |
|---|---|
| `FLOWERY_SECRET` | Ключ підпису сесій |
| `FLOWERY_ADMIN_PASSWORD` | Пароль адміністратора |
| `FLASK_DEBUG` | `1` для розробки, `0` для продакшну |
| `DATABASE_PATH` | Шлях до бази в контейнері (`/app/data/database.db`) |

Повний перелік — у `.env.example`.

### Образ
- Базовий образ: `python:3.13-slim`.
- Багатоетапна збірка: залежності встановлюються на етапі `builder`, у фінальний образ копіюється лише готове середовище.
- Застосунок працює від користувача `appuser`, не від `root`.
- Розмір образу: [вкажіть з `docker images`].

### Дані
База зберігається у named volume `sqlite_data`. `docker compose down` дані не видаляє, `docker compose down -v` видаляє.
Резервні копії: `bash scripts/backup.sh`, відновлення: `bash scripts/restore.sh backups/файл.db`. Деталі: [docs/docker/backup.md](docs/docker/backup.md).

### Архітектура та проблеми
- Схема архітектури: [docs/docker/architecture.md](docs/docker/architecture.md)
- Типові проблеми і рішення: [docs/docker/troubleshooting.md](docs/docker/troubleshooting.md)

### Скріншоти
[додайте: `docker compose ps` з healthy, сайт у браузері, результат `backup.sh`, сторінка через Nginx]
