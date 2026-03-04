import os
import sys

# Замени Aleks121 на свой логин PythonAnywhere
path = '/home/Aleks121/qaznews_django'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'qaznews.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
