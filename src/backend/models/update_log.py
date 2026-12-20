# -*- coding: utf-8 -*-
"""update_log.py —— update_logs 表的 ORM 模型 UpdateLog（修改日志）。

字段与 testf.py 里的同名模型、旧库 smart-agent-db-test 的 update_logs 表保持一致：
  update_day（主键，整数）/ name_id（修改人）/ content（修改文件名称）
  create_time / update_time（创建时间、更新时间）
用途：记录团队每个人的修改日志——哪一天、谁、改了哪个文件。

注意：这张表的时间字段叫 create_time / update_time（不是 created_at / updated_at），
所以它继承 Base、不继承 TimestampMixin，自己写这两个字段。"""
from datetime import datetime

from sqlalchemy import DateTime, String, func
from sqlalchemy.orm import Mapped, mapped_column

from src.backend.models.base import Base


class UpdateLog(Base):
    __tablename__ = "update_logs"

    update_day: Mapped[int] = mapped_column(
        primary_key=True,
        comment="修改时间（第一天起算作1，为2026.12.07）",
    )
    name_id: Mapped[str] = mapped_column(String(255), comment="修改人")
    content: Mapped[str] = mapped_column(String(255), comment="修改文件名称")
    create_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=func.now(), comment="创建时间"
    )
    update_time: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=func.now(), onupdate=func.now(), comment="更新时间"
    )
