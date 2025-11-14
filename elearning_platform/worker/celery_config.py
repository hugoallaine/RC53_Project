from celery import Celery
import os

app = Celery('tasks', broker=os.getenv("CELERY_BROKER_URL", "redis://redis_default_host:6379/0"))
