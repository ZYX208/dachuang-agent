# -*- coding: utf-8 -*-
"""core —— 基础设施层：配置与数据库连接。

config.py   读仓库根目录 .env，拼数据库连接串；
database.py 创建异步引擎、会话工厂和 FastAPI 的 get_db 依赖。
其它层只从这里拿配置和会话，不自己读 .env、不自己 create_engine。"""
