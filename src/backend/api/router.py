# -*- coding: utf-8 -*-
"""router.py —— 总路由：把各子路由汇总成一个 api_router。

app.py 只需 app.include_router(api_router) 一次；
新增 api/routes/xxx.py 后，在这里 include_router(xxx.router) 一次即生效。
目前已挂载：health（/、/api/health）、test_accounts（/api/test-accounts 的增删改查）。"""
from fastapi import APIRouter

from src.backend.api.routes import health, test_accounts

api_router = APIRouter()
api_router.include_router(health.router)
api_router.include_router(test_accounts.router)
