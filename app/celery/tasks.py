import asyncio
from datetime import datetime

from app.celery.client_celery import celery_app
from app.client.client_derbit import get_index_price
from app.database.base import SessionLocal
from app.database.models import CryptocurrencyPrice
from app.repository.repo_price import PriceRepository


@celery_app.task
def collect_price_task(ticker: str):
    db = SessionLocal()

    try:
        # Вызвать асинхронную функцию
        price_value = asyncio.run(get_index_price(ticker))

        price_obj = CryptocurrencyPrice(
            ticker=ticker,
            price=price_value,
            timestamp=datetime.utcnow()
        )

        repo = PriceRepository(db)
        repo.add(price_obj)

        print(f"[OK] Saved {ticker}: {price_value}")

    finally:
        db.close()
