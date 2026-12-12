from pydantic import BaseModel, Field
from typing import Optional
import time

# Модель для создания (id еще нет, его сгенерирует сервер)
class ItemCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    created_at: float = Field(time.time())

# Модель для обновления (все поля опциональны, чтобы можно было обновить частично)
class ItemUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=100)

# Полная модель, которую мы возвращаем клиенту (с id)
class Item(BaseModel):
    id: str
    name: str
    created_at: float