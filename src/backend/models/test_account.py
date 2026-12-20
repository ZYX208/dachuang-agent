# -*- coding: utf-8 -*-
"""test_account.py —— test_accounts 表的 ORM 模型 TestAccount。

一个类对应一张表、一个实例对应一行：
  id / account_name（唯一） / platform / status（active / paused / revoked） / note；
created_at、updated_at 两个时间字段来自 TimestampMixin。

谁用它：services/test_account_service.py 的增删改查、db/db_crud_demo.py 的演练脚本。"""
from sqlalchemy import BigInteger, CheckConstraint, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from src.backend.models.base import Base, TimestampMixin


class TestAccount(Base, TimestampMixin):
    __tablename__ = "test_accounts"
    __table_args__ = (
        CheckConstraint("status IN ('active', 'paused', 'revoked')", name="ck_test_accounts_status"),
        {"comment": "小账号表————这里是正式版本"},
    )

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, autoincrement=True)
    account_name: Mapped[str] = mapped_column(
        String(60), nullable=False, unique=True, comment="小账号名称，唯一"
    )
    platform: Mapped[str] = mapped_column(
        String(20), nullable=False, server_default="douyin", comment="douyin / xiaohongshu / weibo"
    )
    status: Mapped[str] = mapped_column(
        String(20), nullable=False, server_default="active", comment="active 授权有效 / paused 暂停 / revoked 已撤销"
    )
    note: Mapped[str | None] = mapped_column(Text, comment="备注")
