from datetime import datetime
from app.database.base import SessionLocal
from app.database.models import CryptocurrencyPrice

# Создаем сессию
db = SessionLocal()

try:
    # Добавляем данные
    price = CryptocurrencyPrice(
        ticker="BTC",
        price=45000.50,
        timestamp=datetime.utcnow()
    )
    db.add(price)
    db.commit()
    print("✓ Данные добавлены")
    
    # Получаем данные
    result = db.query(CryptocurrencyPrice).first()
    print(f"✓ Получены данные: {result.ticker} = {result.price}")
    
except Exception as e:
    print(f"✗ Ошибка: {e}")
finally:
    db.close()
