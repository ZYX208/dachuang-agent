# -*- coding: utf-8 -*-
"""test_account.py —— 小账号接口的 Pydantic 契约（入参 / 出参）。

TestAccountCreate：POST 新增的请求体（account_name 必填，platform/status 有默认值）
TestAccountUpdate：PATCH 修改的请求体（全部可选；配合 exclude_unset 只改传了的字段）
TestAccountOut   ：返回给前端的字段（from_attributes=True，可直接从 ORM 对象读取）"""
from datetime import datetime
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

AccountStatus = Literal["active", "paused", "revoked"]


class TestAccountCreate(BaseModel):
    account_name: str = Field(..., max_length=60, description="小账号名称")
    platform: str = Field(default="douyin", max_length=20)
    status: AccountStatus = "active"
    note: str | None = None


class TestAccountUpdate(BaseModel):
    """全部字段可选；配合 model_dump(exclude_unset=True) 只改传进来的字段。"""

    account_name: str | None = Field(default=None, max_length=60)
    platform: str | None = Field(default=None, max_length=20)
    status: AccountStatus | None = None
    note: str | None = None


class TestAccountOut(BaseModel):
    id: int
    account_name: str
    platform: str
    status: str
    note: str | None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
