# -*- coding: utf-8 -*-
"""backend —— SmartAgent 后端包（第 16 周）。

后端按职责分层：core（配置/数据库）→ models（ORM 表）→ schemas（入参出参）→
services（业务逻辑）→ api（路由）→ app（装配入口）。
本文件只标记 backend 是一个 Python 包，不写业务代码。
启动：uvicorn src.backend.app:app --reload"""
