# -*- coding: utf-8 -*-
"""deps.py —— 路由公共依赖。

common_parameters：校验分页查询参数 skip（>=0）与 limit（1~60），
路由里写 commons = Depends(common_parameters) 就能拿到 {"skip": ..., "limit": ...}。"""
from fastapi import Query


async def common_parameters(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=60),
):
    return {"skip": skip, "limit": limit}
