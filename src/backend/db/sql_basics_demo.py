# -*- coding: utf-8 -*-
"""sql_basics_demo.py —— 第 16 周 SQL 基础演示脚本（学习用，不参与 Web 服务）。

演示四件事：
  ① test_accounts 上的多条件过滤 + 排序（where(platform, status) + order_by）；
  ② 重复 account_name 触发唯一约束（IntegrityError → rollback）；
  ③ 外键约束：临时建 demo_merchants / demo_accounts，非法 merchant_id 被拒；
  ④ ON DELETE CASCADE：删商家，名下账号自动删除（最后清掉 demo 表）。
用法（仓库根目录）：python src/backend/db/sql_basics_demo.py"""
import asyncio
import sys
from pathlib import Path

from sqlalchemy import ForeignKey, String, delete, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.backend.core.config import get_settings  # noqa: E402
from src.backend.models import TestAccount  # noqa: E402


class DemoBase(DeclarativeBase):
    pass


class DemoMerchant(DemoBase):
    __tablename__ = "demo_merchants"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)


class DemoAccount(DemoBase):
    __tablename__ = "demo_accounts"

    id: Mapped[int] = mapped_column(primary_key=True)
    merchant_id: Mapped[int] = mapped_column(
        ForeignKey("demo_merchants.id", ondelete="CASCADE"), nullable=False
    )
    account_name: Mapped[str] = mapped_column(String(60), unique=True, nullable=False)


async def main() -> None:
    settings = get_settings()
    engine = create_async_engine(settings.database_url)
    SessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)
    print("database:", settings.DB_HOST, settings.DB_PORT, settings.DB_NAME)

    # ---------- ① 多条件过滤 + 排序 ----------
    async with SessionLocal() as session:
        stmt = (
            select(TestAccount)
            .where(TestAccount.platform == "douyin", TestAccount.status == "active")
            .order_by(TestAccount.id.desc())
        )
        print("\n① 多条件过滤 + 排序")
        print("   SQL:", stmt.compile(dialect=engine.dialect))
        rows = (await session.scalars(stmt)).all()
        print("   命中:", [(a.id, a.account_name, a.platform, a.status) for a in rows])

    # ---------- ② 唯一约束 ----------
    print("\n② 唯一约束：account_name 重复")
    async with SessionLocal() as session:
        session.add(TestAccount(account_name="test_shop_01", platform="douyin", status="active"))
        try:
            await session.commit()
            print("   !! 没触发唯一约束，请检查表结构")
        except IntegrityError:
            await session.rollback()
            print("   重复的 account_name 被数据库拒绝（IntegrityError），已回滚")

    # ---------- ③ 外键关联 ----------
    print("\n③ 外键关联（临时 demo 表，结束后删除）")
    async with engine.begin() as conn:
        await conn.run_sync(DemoBase.metadata.drop_all)
        await conn.run_sync(DemoBase.metadata.create_all)
    try:
        async with SessionLocal() as session:
            session.add(DemoMerchant(id=1, name="演示商家 A"))
            await session.commit()
            session.add(DemoAccount(id=1, merchant_id=1, account_name="demo_acc_1"))
            await session.commit()
            print("   插入：商家 1 + 账号 1（merchant_id=1）")

            stmt = select(DemoAccount.account_name, DemoMerchant.name).join(
                DemoMerchant, DemoAccount.merchant_id == DemoMerchant.id
            )
            print("   关联查询:", (await session.execute(stmt)).all())

            session.add(DemoAccount(id=2, merchant_id=999, account_name="demo_acc_bad"))
            try:
                await session.commit()
                print("   !! 外键没生效，请检查")
            except IntegrityError:
                await session.rollback()
                print("   merchant_id=999 不存在 → 外键约束拒绝插入（IntegrityError）")

            await session.execute(delete(DemoMerchant).where(DemoMerchant.id == 1))
            await session.commit()
            left = (await session.scalars(select(DemoAccount))).all()
            print("   删掉商家 1 后剩余账号数:", len(left), "（ON DELETE CASCADE）")
    finally:
        async with engine.begin() as conn:
            await conn.run_sync(DemoBase.metadata.drop_all)

    await engine.dispose()
    print("\n完成：多条件过滤 / 排序 / 唯一约束 / 外键关联 演示结束。")


if __name__ == "__main__":
    asyncio.run(main())
