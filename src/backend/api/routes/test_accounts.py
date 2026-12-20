# -*- coding: utf-8 -*-
"""test_accounts.py —— 小账号的 HTTP 接口（/api/test-accounts）。

路由只做三件事：接参数（FastAPI 自动校验）→ 调 services/test_account_service → 组装 code/msg/data。
接口：POST 新增、GET 列表、GET /{id} 详情、PATCH /{id} 修改、DELETE /{id} 删除。
错误：查不到 404；account_name 唯一冲突 409；参数/请求体不合法 422。"""
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from src.backend.api.deps import common_parameters
from src.backend.core.database import get_db
from src.backend.models import TestAccount
from src.backend.schemas.test_account import (
    TestAccountCreate,
    TestAccountOut,
    TestAccountUpdate,
)
from src.backend.services import test_account_service as service

router = APIRouter(prefix="/api/test-accounts", tags=["test_accounts"])


def _out(account: TestAccount) -> dict:
    return TestAccountOut.model_validate(account).model_dump(mode="json")


@router.post("", summary="新增小账号")
async def create_account(payload: TestAccountCreate, db: AsyncSession = Depends(get_db)):
    try:
        account = await service.create_account(db, payload)
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=409, detail="account_name 已存在")
    return {"code": 0, "msg": "创建成功", "data": _out(account)}


@router.get("", summary="小账号列表")
async def list_accounts(
    commons: dict = Depends(common_parameters),
    db: AsyncSession = Depends(get_db),
):
    accounts = await service.list_accounts(db, skip=commons["skip"], limit=commons["limit"])
    return {
        "code": 0,
        "msg": "ok",
        "data": {"total": len(accounts), "items": [_out(a) for a in accounts]},
    }


@router.get("/{account_id}", summary="按 id 查小账号")
async def get_account(account_id: int, db: AsyncSession = Depends(get_db)):
    account = await service.get_account(db, account_id)
    if account is None:
        raise HTTPException(status_code=404, detail="账号不存在")
    return {"code": 0, "msg": "ok", "data": _out(account)}


@router.patch("/{account_id}", summary="修改小账号")
async def update_account(
    account_id: int,
    payload: TestAccountUpdate,
    db: AsyncSession = Depends(get_db),
):
    account = await service.get_account(db, account_id)
    if account is None:
        raise HTTPException(status_code=404, detail="账号不存在")
    try:
        account = await service.update_account(db, account, payload)
    except IntegrityError:
        await db.rollback()
        raise HTTPException(status_code=409, detail="account_name 已存在")
    return {"code": 0, "msg": "修改成功", "data": _out(account)}


@router.delete("/{account_id}", summary="删除小账号")
async def delete_account(account_id: int, db: AsyncSession = Depends(get_db)):
    account = await service.get_account(db, account_id)
    if account is None:
        raise HTTPException(status_code=404, detail="账号不存在")
    await service.delete_account(db, account)
    return {"code": 0, "msg": "删除成功", "data": None}
