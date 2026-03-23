#!/usr/bin/env bash
set -o errexit
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate
export DJANGO_SUPERUSER_PASSWORD=admin123
python manage.py createsuperuser --noinput --username admin --email admin@admin.com || true