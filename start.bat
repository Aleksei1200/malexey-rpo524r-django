@echo off
echo === Установка Django ===
pip install django==4.2.9

echo === Создание базы данных ===
python manage.py migrate

echo === Загрузка данных (12 постов, категории, реклама) ===
python manage.py loaddata news/fixtures/initial_data.json

echo === Создание админа ===
python manage.py createsuperuser --username admin --email admin@qaznews.kz --noinput
python manage.py shell -c "from django.contrib.auth.models import User; u=User.objects.get(username='admin'); u.set_password('admin123'); u.save(); print('Пароль admin123 установлен')"

echo.
echo === ГОТОВО! ===
echo Сайт:    http://127.0.0.1:8000
echo Админка: http://127.0.0.1:8000/admin
echo Логин: admin   Пароль: admin123
echo.

python manage.py runserver
pause
