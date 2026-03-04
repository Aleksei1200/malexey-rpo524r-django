# QazNews — Django проект

## ЗАПУСК

### Windows — двойной клик на start.bat

### Mac/Linux:
  bash start.sh

### Вручную:
  pip install django==4.2.9
  python manage.py migrate
  python manage.py loaddata news/fixtures/initial_data.json
  python manage.py createsuperuser
  python manage.py runserver

Сайт: http://127.0.0.1:8000
Админка Django: http://127.0.0.1:8000/admin  (admin / admin123)

## Деплой PythonAnywhere

1. Загрузи zip, в Bash консоли:
   unzip qaznews_django.zip
   cd qaznews_django
   pip install django==4.2.9 --user
   python manage.py migrate
   python manage.py loaddata news/fixtures/initial_data.json
   python manage.py createsuperuser

2. Web -> Add new web app -> Manual -> Python 3.10

3. WSGI файл:
   import sys, os
   sys.path.insert(0, '/home/Aleks121/qaznews_django')
   os.environ['DJANGO_SETTINGS_MODULE'] = 'qaznews.settings'
   from django.core.wsgi import get_wsgi_application
   application = get_wsgi_application()

4. Reload
