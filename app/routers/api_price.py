from datetime import datetime
from fastapi import APIRouter
from app.routers.deps import PriceServiceDep
from pydantic import BaseModel



router = APIRouter(tags=["prices"])

class PriceResponse(BaseModel):
    ticker: str
    price: float
    timestamp: datetime

    class Config:
        orm_mode = True
@router.get("/", response_model=list[PriceResponse])
def get_prices(
    ticker: str,
    service: PriceServiceDep
):
    return service.get_all(ticker)


@router.get("/latest", response_model=PriceResponse)
def get_latest_price(ticker: str, service: PriceServiceDep):
    return service.get_latest(ticker)

@router.get("/by-date", response_model=list[PriceResponse])
def get_prices_by_date(
    ticker: str,
    date_from: datetime,
    date_to: datetime,
    service: PriceServiceDep
):
    return service.get_by_date(ticker, date_from, date_to)