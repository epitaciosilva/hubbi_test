import os

from celery import Celery
from celery.schedules import crontab

from django.conf import settings

# set the default Django settings module for the 'celery' program.
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "hubbi_task.settings")

app = Celery("Hubbi")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.conf.broker_url = settings.REDIS_URL

RESTOCK_AUTOPARTS = "autoparts.tasks.task_restock_autoparts"

app.autodiscover_tasks()

app.conf.beat_schedule = {
    "restock-autopars": {
        "task": RESTOCK_AUTOPARTS,
        # Executar uma vez ao dia, a meia noite.
        "schedule": crontab(),
    }
}
