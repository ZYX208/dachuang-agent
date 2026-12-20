# -*- coding: utf-8 -*-
"""init_db.py —— 按 .env 的配置准备数据库：库不存在就建库，再按 ORM 模型建表。

做什么：
  1. 连到同一台 PostgreSQL 的 postgres 维护库，查 pg_database 里有没有 .env 写的 DB_NAME
     （本项目是 dachuang）；没有就用 CREATE DATABASE 建一个 UTF8 库；
  2. 连到目标库，用 Base.metadata.create_all 建好所有 ORM 表（test_accounts 等）。
用法（仓库根目录）：
    python src/backend/db/init_db.py
只改库结构，不插数据、不删数据；库和表已存在时什么都不做。
"""
import asyncio
import sys
from pathlib import Path

from sqlalchemy import text
from sqlalchemy.engine import make_url
from sqlalchemy.ext.asyncio import create_async_engine

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.backend.core.config import get_settings  # noqa: E402
from src.backend.models import Base  # noqa: E402


async def main() -> None:
    settings = get_settings()
    target = settings.DB_NAME
    print("目标数据库:", target)

    # ① 连到 postgres 维护库，看目标库是否存在（CREATE DATABASE 不能在事务里，要 AUTOCOMMIT）
    url = make_url(settings.database_url)
    admin = create_async_engine(url.set(database="postgres"), isolation_level="AUTOCOMMIT")
    async with admin.connect() as conn:
        exists = (
            await conn.execute(text("SELECT 1 FROM pg_database WHERE datname = :n"), {"n": target})
        ).scalar()
        if exists:
            print("数据库已存在:", target)
        else:
            safe = target.replace('"', '""')
            await conn.exec_driver_sql(
                f"CREATE DATABASE \"{safe}\" ENCODING 'UTF8' TEMPLATE template0"
            )
            print("已创建数据库:", target)
    await admin.dispose()

    # ② 连到目标库，按 ORM 模型建表（已存在的不动）
    engine = create_async_engine(settings.database_url)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
        tables = (
            await conn.execute(
                text("SELECT tablename FROM pg_tables WHERE schemaname = 'public' ORDER BY 1")
            )
        ).scalars().all()
    await engine.dispose()
    print("当前库里的表:", ", ".join(tables) if tables else "(无)")
    print("完成：数据库与表已就绪。")


if __name__ == "__main__":
    asyncio.run(main())
