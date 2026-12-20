# -*- coding: utf-8 -*-
"""base.py —— ORM 基类与公共时间字段。

Base：DeclarativeBase 的子类，所有表模型都继承它；Base.metadata 记录全部表结构（create_all 用它）。
TimestampMixin：给继承它的表加上 created_at / updated_at 两列（默认 now()，ORM 更新时 updated_at 自动刷新）。"""
from datetime import datetime

from sqlalchemy import DateTime, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """所有 ORM 模型的基类；后续 Alembic 迁移用 Base.metadata。"""


class TimestampMixin:
    """公共时间字段，供业务表继承。

    字段名沿用第 15 周 test_accounts 的 created_at / updated_at，避免改表。
    """

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        comment="创建时间",
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),  # ORM 更新对象时自动刷新
        comment="更新时间",
    )
