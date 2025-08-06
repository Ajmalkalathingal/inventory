
# import os
# from celery import Celery

# # Setting the default Django settings module
# os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ecommerce.settings')

# app = Celery('ecommerce')

# # app.conf.broker_url = os.getenv('CELERY_BROKER_URL', 'redis://redis:6379/0')
# # app.conf.result_backend = os.getenv('CELERY_BACKEND', 'redis://redis:6379/0')

# app.config_from_object('django.conf:settings', namespace='CELERY')

import os

from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "ecommerce.settings")
app = Celery("ecommerce")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks()