from app.repository.repo_price import PriceRepository

class PriceService:
    def __init__(self, repo: PriceRepository):
        self.repo = repo

    def get_all(self, ticker: str):
        return self.repo.get_all_by_ticker(ticker)

    def get_latest(self, ticker: str):
        return self.repo.get_latest_by_ticker(ticker)

    def get_by_date(self, ticker: str, date_from, date_to):
        return self.repo.get_by_ticker_and_date(ticker, date_from, date_to)
