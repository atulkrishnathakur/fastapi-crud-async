from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from app.config.constants import DATABASE_URL
from typing import Annotated
from fastapi import Depends
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.ext.asyncio import async_sessionmaker
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine

engine = create_async_engine(DATABASE_URL, echo=True) # remove echo=True from production
async_session = async_sessionmaker(engine, expire_on_commit=False) # sessionmaker() is better than Session

async def get_session():
    async with async_session() as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]
