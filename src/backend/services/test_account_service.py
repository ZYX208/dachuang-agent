# -*- coding: utf-8 -*-
"""test_account_service.py —— 小账号的增删改查业务逻辑。

每个函数的第一个参数都是 AsyncSession（路由用 Depends(get_db) 注入）：
  create_account(db, payload)            新增：add → commit → refresh
  list_accounts(db, skip, limit)         列表：select ... order_by ... offset/limit
  get_account(db, account_id)            按主键查，查不到返回 None
  update_account(db, account, payload)   只改 payload 里传了的字段，commit 后 refresh
  delete_account(db, account)            删除对象并提交

约定：写操作在函数内显式 commit；唯一约束冲突的 IntegrityError 由路由转成 409。"""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.backend.models import TestAccount
from src.backend.schemas.test_account import TestAccountCreate, TestAccountUpdate


async def create_account(db: AsyncSession, payload: TestAccountCreate) -> TestAccount:
    account = TestAccount(**payload.model_dump())
    db.add(account)
    await db.commit()
    await db.refresh(account)
    return account


async def list_accounts(db: AsyncSession, skip: int = 0, limit: int = 10) -> list[TestAccount]:
    stmt = select(TestAccount).order_by(TestAccount.id).offset(skip).limit(limit)
    return list((await db.scalars(stmt)).all())


async def get_account(db: AsyncSession, account_id: int) -> TestAccount | None:
    return await db.get(TestAccount, account_id)


async def update_account(
    db: AsyncSession, account: TestAccount, payload: TestAccountUpdate
) -> TestAccount:
    for field, value in payload.model_dump(exclude_unset=True).items():
        setattr(account, field, value)
    await db.commit()
    await db.refresh(account)
    return account


async def delete_account(db: AsyncSession, account: TestAccount) -> None:
    await db.delete(account)
    await db.commit()
