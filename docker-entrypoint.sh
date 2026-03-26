#!/bin/sh
set -e

# Wait for Postgres to be available (if configured)
if [ -n "$POSTGRES_HOST" ]; then
  echo "Waiting for Postgres at $POSTGRES_HOST:$POSTGRES_PORT..."
  python - <<'PY'
import os, time
import psycopg2
host = os.getenv('POSTGRES_HOST', 'db')
port = int(os.getenv('POSTGRES_PORT', 5432))
user = os.getenv('POSTGRES_USER', 'postgres')
password = os.getenv('POSTGRES_PASSWORD', 'postgres')
db = os.getenv('POSTGRES_DB', 'kitty_db')
for i in range(60):
	try:
		conn = psycopg2.connect(host=host, port=port, user=user, password=password, dbname=db)
		conn.close()
		print('Postgres is available')
		break
	except Exception as e:
		print('Postgres not ready, retrying...', str(e))
		time.sleep(1)
else:
	print('Timed out waiting for Postgres')
	raise SystemExit(1)
PY
fi

echo "Running migrations..."
echo "Collecting static files..."
python manage.py collectstatic --noinput || true
echo "Running migrations..."
python manage.py migrate --noinput

exec "$@"
