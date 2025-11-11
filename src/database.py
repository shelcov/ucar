from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker

from src.config import settings


engine = create_async_engine(
    settings.DATABASE_URL,
    echo=True,
    future=True,
)


AsyncSessionLocal = async_sessionmaker(
    engine,
    expire_on_commit=False,
)


async def get_session():
    async with AsyncSessionLocal() as session:
        try:
            yield session
        finally:
            await session.close()
