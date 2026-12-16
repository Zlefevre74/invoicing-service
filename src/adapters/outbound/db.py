from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import AsyncSession, AsyncEngine, create_async_engine, async_sessionmaker

from config import settings

engine: AsyncEngine = create_async_engine(settings.postgres_url, pool_pre_ping=True)

SessionFactory = async_sessionmaker(bind=engine, expire_on_commit=False, class_=AsyncSession)

async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with SessionFactory() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise

async def get_read_session() -> AsyncGenerator[AsyncSession, None]:
    async with SessionFactory() as session:
        yield session