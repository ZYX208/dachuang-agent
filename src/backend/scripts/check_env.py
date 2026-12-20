# -*- coding: utf-8 -*-
"""check_env.py —— 环境自检脚本（只读，不连接数据库、不改任何配置）。

检查 Python 版本（要求 >=3.11）、Git 是否在 PATH、psql 是否可用（PATH 找不到时自动去
C:/Program Files/PostgreSQL/*/bin 下找），逐项打印 [OK]/[WARN]/[FAIL] 并汇总。
用法（仓库根目录）：python src/backend/scripts/check_env.py"""
import glob
import os
import platform
import shutil
import subprocess
import sys

MIN_PY = (3, 11)
results = []


def first_line(text):
    lines = [ln.strip() for ln in (text or "").splitlines() if ln.strip()]
    return lines[0] if lines else ""


def run(cmd):
    try:
        out = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
        return first_line(out.stdout or out.stderr)
    except Exception:
        return ""


def check(name, ok, detail, warn=False):
    tag = "WARN" if (ok and warn) else ("OK  " if ok else "FAIL")
    results.append((name, ok, detail))
    print("[{}] {:<8} {}".format(tag, name, detail))


def find_psql():
    r"""先看 PATH，再看默认安装目录（Program Files\PostgreSQL\<版本>\bin）。"""
    exe = shutil.which("psql")
    if exe:
        return exe, True
    for base in (r"C:\Program Files\PostgreSQL", r"C:\Program Files (x86)\PostgreSQL"):
        found = sorted(glob.glob(os.path.join(base, "*", "bin", "psql.exe")), reverse=True)
        if found:
            return found[0], False
    return None, False


def main():
    py = platform.python_version()
    check("Python", sys.version_info[:2] >= MIN_PY, "{}（要求 >= {}.{}）".format(py, *MIN_PY))

    git = shutil.which("git")
    check("Git", bool(git), run(["git", "--version"]) if git else "未找到 git，请安装后重开终端")

    psql, in_path = find_psql()
    if psql and in_path:
        check("psql", True, run([psql, "--version"]))
    elif psql:
        check(
            "psql",
            True,
            "{}（未加入 PATH；建议把 {} 加入 PATH 后重开终端）".format(
                run([psql, "--version"]), os.path.dirname(psql)
            ),
            warn=True,
        )
    else:
        check(
            "psql",
            False,
            "未找到 psql：请安装 PostgreSQL 15+，或检查 C:\\Program Files\\PostgreSQL\\<版本>\\bin",
        )

    createdb = os.path.join(os.path.dirname(psql), "createdb.exe") if psql else ""
    print("[INFO] createdb：{}".format(createdb if createdb and os.path.exists(createdb) else "未找到（可用 psql -c \"CREATE DATABASE ...\" 代替）"))

    failed = [n for n, ok, _ in results if not ok]
    print("-" * 48)
    if failed:
        print("未通过：{}。按上面的提示修复后重新运行。".format("、".join(failed)))
        return 1
    print("全部通过：可以进入建库与建表步骤。")
    return 0


if __name__ == "__main__":
    sys.exit(main())
