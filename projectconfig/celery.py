import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "projectconfig.settings")

app = Celery("projectconfig")

# Use Django settings
app.config_from_object("django.conf:settings", namespace="CELERY")

# Auto-discover tasks
app.autodiscover_tasks()
