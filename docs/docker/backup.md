# Резервні копії та відновлення бази Flowery

## Де зберігається база
База database.db лежить у named volume lowery_sqlite_data (точна назва: docker volume ls), у контейнері — в /app/data.

## Створити резервну копію
`ash
bash scripts/backup.sh
`
Файл з'явиться в ackups/flowery_РРРРММДД_ГГММСС.db.

## Відновити з копії
`ash
bash scripts/restore.sh backups/ім'я_файлу.db
`

## Перевірка збереження даних
1. Додано тестовий букет через адмінку.
2. Виконано docker compose down (без -v) та docker compose up -d — букет зберігся.
3. Перевірено резервну копію (ash scripts/backup.sh), додано ще один букет та відновлено попередній стан через ash scripts/restore.sh.
4. Перевірено docker compose down -v — volume видалено, після docker compose up -d база ініціалізувалася заново зі стартовими даними з schema/*.sql.

## Чому не cp
Під час роботи застосунку SQLite може записувати зміни або тримати журнал/WAL-файли, тому звичайне копіювання файлу (cp) здатне створити неконсистентну копію. Метод sqlite3.Connection.backup() копіює стан бази на рівні транзакцій SQLite.
