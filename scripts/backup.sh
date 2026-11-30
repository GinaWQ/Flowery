#!/usr/bin/env bash
# Резервна копія бази Flowery: букети, замовлення, клієнти.
# Запуск з кореня проєкту: bash scripts/backup.sh
set -euo pipefail

# Git Bash на Windows переписує шляхи вигляду /app/... — вимикаємо це
export MSYS_NO_PATHCONV=1

mkdir -p backups
STAMP=$(date +%Y%m%d_%H%M%S)
NAME="flowery_${STAMP}.db"

docker compose exec -T web python -c "
import sqlite3
src = sqlite3.connect('/app/data/database.db')
dst = sqlite3.connect('/tmp/${NAME}')
src.backup(dst)
dst.close()
src.close()
"

docker compose cp "web:/tmp/${NAME}" "backups/${NAME}"
docker compose exec -T web rm "/tmp/${NAME}"

echo "Резервну копію збережено: backups/${NAME}"