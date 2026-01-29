from celery import Celery
from celery.schedules import schedule

celery_app = Celery(
    "crypto_tasks",
    broker="redis://localhost:6379/0",
    backend="redis://localhost:6379/0"
)

celery_app.conf.timezone = "UTC"

celery_app.conf.beat_schedule = {
    "collect-btc-price-every-60-seconds": {
        "task": "app.celery.tasks.collect_price_task",
        "schedule": 60.0,
        "args": ("BTC",),
    },
    "collect-eth-price-every-60-seconds": {
        "task": "app.celery.tasks.collect_price_task",
        "schedule": 60.0,
        "args": ("ETH",),
    },
}