#!/bin/sh
set -e  # Exit immediately if a command exits with a non-zero status

# Generate a timestamp and define the backup file path
STAMP=$(date +'%Y-%m-%d_%H-%M-%S')
FILE="/backups/${PGDATABASE}_${STAMP}.sql"

echo "[backup] Starting backup at $(date -Is)"
# Perform the database backup
pg_dump -h "$PGHOST" -p "$PGPORT" -U "$PGUSER" "$PGDATABASE" > "$FILE"
echo "[backup] Backup complete: $FILE"

#delete backup after 5 days
find /backups -type f -name "*.sql" -mtime +5 -delete