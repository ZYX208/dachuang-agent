# src/backend/db/

数据库脚本（责任人：张力天）。

- `001_init_test.sql`：第 15 周的建表与增删改查演练，SQL 版，可反复执行。
- `db_crud_demo.py`：同一套操作的 Python 版，**异步 ORM（AsyncSession + asyncpg）**，读 `.env` 配置，步骤与 SQL 脚本一一对应。

```bash
psql -U postgres -d dachuang -f src/backend/db/001_init_test.sql   # SQL 版
python src/backend/db/db_crud_demo.py                                     # 异步 ORM 版
```

两者都会先删表再建 `test_accounts`，终态固定为 2 行，可放心重复运行。
Python 版建表用 `Base.metadata.drop_all / create_all`（`conn.run_sync` 包一层），增删改查用 `await session...`。
第 2 周起正式表结构改由 Alembic 迁移管理（`alembic/versions/`），本目录只保留一次性初始化与排障脚本。

- `sql_basics_demo.py`：第 16 周 SQL 基础演示（多条件过滤 + 排序、唯一约束、外键关联 / ON DELETE CASCADE），临时 demo 表跑完自动删除。

  ```bash
  python src/backend/db/sql_basics_demo.py
  ```
