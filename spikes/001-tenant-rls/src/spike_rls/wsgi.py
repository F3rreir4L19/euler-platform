
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "spike_rls.settings_runtime")
application = get_wsgi_application()
