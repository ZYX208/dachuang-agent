# -*- coding: utf-8 -*-
"""health.py —— 根路径与健康检查接口（第 16 周交付）。

GET /：确认服务已启动。
GET /api/health：Depends(get_db) 拿会话后执行 SELECT 1，真正检查数据库连通性：
  连通 → 200 {"code":0,"msg":"ok","data":{"status":"up","database":"connected"}}
  不通 → 503 {"code":503,"msg":"数据库连接失败","data":{"status":"degraded","database":"disconnected",...}}"""
import logging

from fastapi import APIRouter, Depends, status
from fastapi.responses import JSONResponse
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession

from src.backend.core.database import get_db

logger = logging.getLogger("smartagent.api")

router = APIRouter(tags=["health"])


@router.get("/", summary="根路径，快速确认服务已启动")
async def root():
    return {"service": "SmartAgent", "status": "running", "docs": "/docs"}


@router.get("/api/health", summary="健康检查：服务状态与数据库连通性")
async def health_check(db: AsyncSession = Depends(get_db)):
    """异步执行 SELECT 1 验证 PostgreSQL 连通性。

    成功 200：data.status = up、data.database = connected；
    失败 503：data.status = degraded、data.database = disconnected（服务本身仍是启动的）。
    """
    try:
        await db.execute(text("SELECT 1"))
        return {
            "code": 0,
            "msg": "ok",
            "data": {"status": "up", "database": "connected"},
        }
    except Exception as exc:  # 对外只暴露错误类型，堆栈写日志
        logger.exception("健康检查失败：数据库不可用")
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={
                "code": 503,
                "msg": "数据库连接失败",
                "data": {
                    "status": "degraded",
                    "database": "disconnected",
                    "detail": type(exc).__name__,
                },
            },
        )
