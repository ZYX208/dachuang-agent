# -*- coding: utf-8 -*-
"""models —— ORM 模型包的统一出口。

把 Base、TimestampMixin 和所有表模型在这里 import 并导出，
外部统一 from src.backend.models import TestAccount 即可。

注意：新建模型文件后一定要在这里 import 一次，否则启动时 Base.metadata.create_all 看不到新表。"""
from src.backend.models.base import Base, TimestampMixin
from src.backend.models.test_account import TestAccount
from src.backend.models.update_log import UpdateLog

__all__ = ["Base", "TimestampMixin", "TestAccount", "UpdateLog"]
