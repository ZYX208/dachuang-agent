# -*- coding: utf-8 -*-
"""src/backend/app.py —— FastAPI 应用装配入口（总装车间）。

做什么：
    1. 创建 FastAPI 应用对象 app —— uvicorn src.backend.app:app 里的 app 就是它；
    2. lifespan：启动时按 ORM 模型建表（Base.metadata.create_all），退出时释放连接池；
    3. include_router 把 api/router.py 汇总好的总路由挂到 app 上；
    4. 配置 CORS 中间件，放行本地开发的前端来源（以后独立前端联调用）。

请求从此进入：app.py → api/router.py → api/routes/* → services/* → models/* → core/database.py → core/config.py → .env
"""
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from src.backend.api.router import api_router
from src.backend.core.database import async_engine
from src.backend.models import Base

logger = logging.getLogger("smartagent.api")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """启动时按模型建表（DDL 是同步 API，用 conn.run_sync 包一层）；退出时释放连接池。

    建表失败（数据库暂时连不上 / .env 配错）只记日志、不阻止服务启动，
    数据库到底通没通交给 GET /api/health 报告（会返回 503 + disconnected）。
    """
    try:
        async with async_engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    except Exception:
        logger.exception("启动时建表失败：数据库暂不可用；服务继续启动，/api/health 会报告状态")
    yield
    await async_engine.dispose()


app = FastAPI(
    title="SmartAgent API",
    description="面向中小商家的自媒体小账号运营与拟人度评估智能体 · 后端服务（async ORM）",
    version="0.1.0",
    lifespan=lifespan,
)

# 跨域（CORS）：放行浏览器里来自这些地址的请求（本地开发用）。
# 注：Swagger /docs 与本服务同源（都是 127.0.0.1:8000），本身不需要 CORS；
#     这里是给以后独立前端（如 5173 端口）联调预留的。
# allow_credentials=True 时 allow_origins 不能写 ["*"]，必须列具体来源。
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:8000",
        "http://localhost:8000",
        "http://127.0.0.1:5173",
        "http://localhost:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api_router)
