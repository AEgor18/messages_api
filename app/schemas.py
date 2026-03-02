from pydantic import BaseModel, Field
from datetime import datetime


class MessageBase(BaseModel):
    text: str = Field(..., min_length=1, max_length=1000, description="Текст сообщения")


class MessageCreate(MessageBase):
    """Схема для создания сообщения (только text)"""
    pass


class Message(MessageBase):
    """Схема для ответа клиенту (с id и created_at)"""
    id: int
    created_at: datetime

    class Config:
        from_attributes = True
