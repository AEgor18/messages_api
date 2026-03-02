from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional

from . import models, schemas


async def create_message(db: AsyncSession, message: schemas.MessageCreate) -> models.Message:
    db_message = models.Message(text=message.text)
    db.add(db_message)
    await db.commit()
    await db.refresh(db_message)
    return db_message


async def get_messages(db: AsyncSession, skip: int = 0, limit: int = 100) -> List[models.Message]:
    stmt = select(models.Message).order_by(models.Message.created_at.desc()).offset(skip).limit(limit)
    result = await db.execute(stmt)
    return result.scalars().all()


async def get_message_by_id(db: AsyncSession, message_id: int) -> Optional[models.Message]:
    stmt = select(models.Message).where(models.Message.id == message_id)
    result = await db.execute(stmt)
    return result.scalar_one_or_none()


async def delete_message(db: AsyncSession, message_id: int) -> bool:
    stmt = delete(models.Message).where(models.Message.id == message_id)
    result = await db.execute(stmt)
    await db.commit()
    return result.rowcount > 0
