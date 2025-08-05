from celery import Celery
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'safe_transportation.settings')

app = Celery('safe_transportation')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()
