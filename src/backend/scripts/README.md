# src/backend/scripts/

自检与运维脚本（责任人：张力天）。

- `check_env.py`：第 15 周环境自检，只读检查 Python / Git / psql 版本，不连接数据库、不改任何配置，可反复运行。

```bash
python src/backend/scripts/check_env.py
```
