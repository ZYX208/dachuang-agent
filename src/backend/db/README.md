# backend/db/

数据库脚本（责任人：张力天）。

- `001_init_test.sql`：第 15 周的建表与增删改查演练。开头 `DROP TABLE IF EXISTS`，可反复执行。
- 用法：

  ```bash
  psql -U postgres -d media_agent_db -f backend/db/001_init_test.sql
  ```

- 第 2 周起正式表结构改由 Alembic 迁移管理（`alembic/versions/`），本目录只保留一次性初始化与排障脚本。
