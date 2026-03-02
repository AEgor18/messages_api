from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List

from . import schemas, crud
from .database import get_db

router = APIRouter(
    prefix="/messages",
    tags=["messages"],
    responses={404: {"description": "Сообщение не найдено"}}
)


@router.post("/", response_model=schemas.Message, status_code=status.HTTP_201_CREATED)
async def create_message(message: schemas.MessageCreate, db: AsyncSession = Depends(get_db)):
    db_message = await crud.create_message(db, message)
    return db_message


@router.get("/", response_model=List[schemas.Message])
async def get_messages(skip: int = 0, limit: int = 100, db: AsyncSession = Depends(get_db)):
    messages = await crud.get_messages(db, skip=skip, limit=limit)
    return messages


@router.get("/{message_id}", response_model=schemas.Message)
async def get_message(message_id: int, db: AsyncSession = Depends(get_db)):
    message = await crud.get_message_by_id(db, message_id)
    if message is None:
        raise HTTPException(status_code=404, detail="Сообщение не найдено")
    return message


@router.delete("/{message_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_message(message_id: int, db: AsyncSession = Depends(get_db)):
    deleted = await crud.delete_message(db, message_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Сообщение не найдено")
    return None
