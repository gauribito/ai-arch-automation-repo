from celery import Celery
from app.config import CELERY_CONFIG

celery_app = Celery("queueing_project")
celery_app.conf.update(CELERY_CONFIG)

# Auto-discover tasks inside app package
celery_app.autodiscover_tasks(["app"])