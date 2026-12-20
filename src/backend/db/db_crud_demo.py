# -*- coding: utf-8 -*-
"""db_crud_demo.py —— 不启动 Web，用异步 ORM 直接跑一遍 test_accounts 的增删改查。

按 001_init_test.sql 的步骤一一对应：
    SQL 脚本                          本文件
    DROP/CREATE TABLE test_accounts   Base.metadata.drop_all / create_all（run_sync）
    INSERT 三行                       session.add_all([TestAccount(...)]) + commit
    SELECT 全表 / 条件过滤             await session.scalars(select(...))
    UPDATE status                     取出对象改属性 + commit（ORM 工作单元）
    DELETE 一行                       await session.delete(obj) + commit

读仓库根目录 .env 的数据库配置，可重复执行（先删表再建表，终态固定 2 行）。
用法（仓库根目录）：python src/backend/db/db_crud_demo.py"""
import asyncio
import sys
from pathlib import Path

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

# 以脚本方式运行时把仓库根目录加入 sys.path，才能 import src.backend.*
ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.backend.core.config import get_settings  # noqa: E402
from src.backend.models import Base, TestAccount  # noqa: E402


def show(title, rows):
    print("\n-- {} --".format(title))
    if not rows:
        print("(0 rows)")
    for row in rows:
        item = {}
        for key, value in row.items():
            if hasattr(value, "strftime"):  # 时间戳去掉微秒，便于阅读
                if getattr(value, "tzinfo", None) is not None:
                    value = value.astimezone()  # asyncpg 返回 UTC，转成本机时区再显示
                value = value.strftime("%Y-%m-%d %H:%M:%S")
            item[key] = value
        print(item)


def as_dict(account: TestAccount) -> dict:
    """ORM 对象 -> 字典，方便打印。"""
    return {
        "id": account.id,
        "account_name": account.account_name,
        "platform": account.platform,
        "status": account.status,
        "note": account.note,
        "created_at": account.created_at,
        "updated_at": account.updated_at,
    }


async def main() -> int:
    settings = get_settings()
    engine = create_async_engine(settings.database_url)
    print("database: {}:{}/{}".format(settings.DB_HOST, settings.DB_PORT, settings.DB_NAME))

    # ① 重建表（等价于 SQL 的 DROP TABLE IF EXISTS + CREATE TABLE）
    # drop_all/create_all 是同步 API，借 conn.run_sync 在异步连接上执行
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
        await conn.run_sync(Base.metadata.create_all)
    print("CREATE TABLE test_accounts ... done")

    SessionLocal = async_sessionmaker(bind=engine, class_=AsyncSession, expire_on_commit=False)

    async with SessionLocal() as session:
        # ② 插入三行：ORM 里“一行就是一个对象”
        session.add_all(
            [
                TestAccount(account_name="test_shop_01", platform="douyin", note="第15周建表验证-1"),
                TestAccount(account_name="test_shop_02", platform="xiaohongshu", note="第15周建表验证-2"),
                TestAccount(account_name="test_shop_03", platform="douyin", note="第15周建表验证-3"),
            ]
        )
        await session.commit()
        print("INSERT -> 3 rows")

        # ③ 查询全表（scalars 直接拿 ORM 对象）
        accounts = (await session.scalars(select(TestAccount).order_by(TestAccount.id))).all()
        show("SELECT * FROM test_accounts ORDER BY id", [as_dict(a) for a in accounts])

        # ④ 条件过滤 + 排序
        rows = (
            await session.execute(
                select(TestAccount.account_name, TestAccount.platform)
                .where(TestAccount.platform == "douyin", TestAccount.status == "active")
                .order_by(TestAccount.account_name)
            )
        ).all()
        show("WHERE platform='douyin' AND status='active'", [dict(r._mapping) for r in rows])

        # ⑤ 更新一行：取出对象 -> 改属性 -> commit（不需要手写 UPDATE 语句）
        account = await session.scalar(
            select(TestAccount).where(TestAccount.account_name == "test_shop_02")
        )
        account.status = "paused"  # updated_at 由 TimestampMixin 的 onupdate 自动刷新
        await session.commit()
        print("\nUPDATE -> test_shop_02 status=paused")

        # ⑥ 删除一行
        account = await session.scalar(
            select(TestAccount).where(TestAccount.account_name == "test_shop_03")
        )
        await session.delete(account)
        await session.commit()
        print("DELETE -> test_shop_03 removed")

        # ⑦ 复核终态（应为 2 行：test_shop_01 active、test_shop_02 paused）
        accounts = (await session.scalars(select(TestAccount).order_by(TestAccount.id))).all()
        show("FINAL SELECT * FROM test_accounts", [as_dict(a) for a in accounts])

    await engine.dispose()
    print("\nOK: 异步 ORM 版的七步演练全部完成。")
    return 0


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
