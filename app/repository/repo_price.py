from sqlalchemy import select, desc
from app.database.models import CryptocurrencyPrice
from datetime import datetime

class PriceRepository:
    def __init__(self, session):
        self.session = session

    def add(self, price: CryptocurrencyPrice):
        self.session.add(price)
        self.session.commit()

    def get_all_by_ticker(self, ticker: str):
        stmt = select(CryptocurrencyPrice).where(
            CryptocurrencyPrice.ticker == ticker
        ).order_by(CryptocurrencyPrice.timestamp)
        return self.session.scalars(stmt).all()

    def get_latest_by_ticker(self, ticker: str):
        stmt = select(CryptocurrencyPrice).where(
            CryptocurrencyPrice.ticker == ticker
        ).order_by(desc(CryptocurrencyPrice.timestamp)).limit(1)
        return self.session.scalars(stmt).first()

    def get_by_ticker_and_date(self, ticker: str, date_from: datetime, date_to: datetime):
        stmt = select(CryptocurrencyPrice).where(
            CryptocurrencyPrice.ticker == ticker,
            CryptocurrencyPrice.timestamp.between(date_from, date_to)
        ).order_by(CryptocurrencyPrice.timestamp)
        return self.session.scalars(stmt).all()
