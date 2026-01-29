from fastapi import FastAPI
from app.routers.api_price import router 

app = FastAPI() 

app.include_router(router=router, prefix='/prices')