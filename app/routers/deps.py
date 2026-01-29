from typing import Annotated
from sqlalchemy.orm import Session
from fastapi import Depends
from app.database.base import get_db, SessionLocal
from app.repository.repo_price import PriceRepository
from app.services.service_price import PriceService

def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

SessionDep = Annotated[Session, Depends(get_db)]

def get_price_repo(session: SessionDep) -> PriceRepository:
    return PriceRepository(session=session)

PriceRepoDep = Annotated[PriceRepository, Depends(get_price_repo)]

def get_price_service(repo: PriceRepoDep) -> PriceService:
    return PriceService(repo)

PriceServiceDep = Annotated[PriceService, Depends(get_price_service)]
