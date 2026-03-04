#!/bin/bash
pip install django==4.2.9
python manage.py migrate
python manage.py loaddata news/fixtures/initial_data.json
python manage.py shell -c "from django.contrib.auth.models import User; User.objects.filter(username='admin').exists() or User.objects.create_superuser('admin','admin@qaznews.kz','admin123')"
python manage.py runserver
