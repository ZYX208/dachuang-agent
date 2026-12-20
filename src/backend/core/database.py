# -*- coding: utf-8 -*-
"""database.py —— 数据库连接层：异步引擎、会话工厂、请求级会话依赖。

做什么：
  · 用 config.py 的 database_url 创建 async_engine（连接池；echo 由 ECHO_SQL 控制）；
  · AsyncSessionLocal：async_sessionmaker 会话工厂，需要会话时调它；
  · get_db()：FastAPI 的 Depends 依赖 —— 每个请求给一个 AsyncSession，出错回滚，结束自动关闭。

约定：get_db 不自动 commit，写操作的 commit 由 services 层显式执行。
谁用它：api/routes/*（Depends(get_db)）、app.py（退出时 dispose）。"""
import logging
from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from src.backend.core.config import get_settings

logger = logging.getLogger(__name__)
settings = get_settings()

async_engine = create_async_engine(
    settings.database_url,
    echo=settings.ECHO_SQL,   # 是否打印 SQL 由 .env 的 ECHO_SQL 控制
    pool_pre_ping=True,       # 连接空闲失效后自动重连
    pool_size=5,
    max_overflow=10,
    pool_recycle=1800,
    pool_timeout=30,
)

AsyncSessionLocal = async_sessionmaker(
    bind=async_engine,
    class_=AsyncSession,
    expire_on_commit=False,  # commit 后仍可读取对象属性（异步下必须，否则会触发隐式 IO）
    autoflush=False,
)


async def get_db() -> AsyncGenerator[AsyncSession, None]:
    """FastAPI 依赖：请求开始时开 AsyncSession，异常时回滚，结束时关闭。"""
    async with AsyncSessionLocal() as session:
        try:
            yield session
        except Exception:
            logger.exception("数据库会话异常，准备回滚")
            await session.rollback()
            raise
