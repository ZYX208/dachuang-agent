# src/backend/

核心业务服务、数据库层、异步任务与浏览器自动化（责任人：张力天）。
当前为 **FastAPI 异步 + SQLAlchemy 2.0 异步 ORM（AsyncSession + asyncpg）**。

## 目录结构（第 16 周建立）

```text
src/backend/
├── __init__.py
├── app.py                      # FastAPI 装配入口：uvicorn src.backend.app:app --reload
├── core/
│   ├── __init__.py
│   ├── config.py               # pydantic-settings 读 .env，拼 postgresql+asyncpg://
│   └── database.py             # async_engine / AsyncSessionLocal / get_db
├── models/
│   ├── __init__.py             # 统一导出 Base 与所有模型（建表前必须 import）
│   ├── base.py                 # Base、TimestampMixin
│   └── test_account.py         # TestAccount 表模型
├── schemas/
│   ├── __init__.py
│   └── test_account.py         # 入参 / 出参 Pydantic 模型
├── services/
│   ├── __init__.py
│   └── test_account_service.py # 增删改查业务逻辑，显式 commit
├── api/
│   ├── __init__.py
│   ├── deps.py                 # 公共依赖（分页参数）
│   ├── router.py               # 汇总子路由
│   └── routes/
│       ├── __init__.py
│       ├── health.py           # / 与 /api/health
│       └── test_accounts.py    # /api/test-accounts CRUD
├── db/                         # 001_init_test.sql、异步 ORM 演练、SQL 基础演示
└── scripts/                    # 环境自检
```

## 依赖方向（只能往左 import，禁止反向）

```text
core/config -> core/database -> models -> schemas -> services -> api/routes -> api/router -> app
```

- 路由只管收参数、调 service、组装响应，不直接写 SQL / ORM 查询。
- service 接收 `AsyncSession` 与 schema，负责业务与事务（显式 commit / rollback）。
- 新增模块照同样套路：`models/x.py` + `schemas/x.py` + `services/x_service.py` + `api/routes/x.py`，在 `models/__init__.py` 导出模型、在 `api/router.py` 挂路由。

## 分层规划（第 1 周起继续落地）

| 内容 | 计划周次 |
| --- | --- |
| `api/` 路由与接口契约、`core/` 日志/异常/统一错误码 | 第 1、3 周 |
| 业务模型与 Alembic 迁移（替换 `create_all`） | 第 2 周 |
| `automation/` Playwright 执行引擎与会话目录 | 第 7 周起 |

约束：`.env`、浏览器会话目录、媒体缓存不得入库。
