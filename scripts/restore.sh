#!/usr/bin/env bash
# Відновлення бази з резервної копії.
# Використання: bash scripts/restore.sh backups/flowery_....db
set -euo pipefail
export MSYS_NO_PATHCONV=1

if [ $# -ne 1 ]; then
    echo "Використання: $0 backups/файл.db"
    exit 1
fi

docker compose stop web
docker compose cp "$1" web:/app/data/database.db
docker compose start web
docker compose exec -T -u root web chown appuser:appuser /app/data/database.db

echo "Базу відновлено з $1"