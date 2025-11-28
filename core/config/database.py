from config.settings import get_settings
from sqlalchemy.ext.asyncio import (
    create_async_engine,
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
)
from typing import Callable
from typing import AsyncGenerator

settings = get_settings()

__async_engine: AsyncEngine | None = None
__session_factory: Callable[[], AsyncSession] | None = None


async def init_db():
    global __async_engine, __session_factory

    if __async_engine is not None:
        return

    __async_engine = create_async_engine(settings.database_url)
    __session_factory = async_sessionmaker(__async_engine)

async def get_async_session() -> AsyncGenerator:
    global __session_factory
    session = __session_factory()
    try:
      yield session
      await session.commit()
    except Exception as e:
      await session.rollback()
      raise e
    finally:
      await session.close()