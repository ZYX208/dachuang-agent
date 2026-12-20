# -*- coding: utf-8 -*-
"""config.py —— 配置中心：全项目唯一读 .env 的地方。

做什么：
  · 库名由 .env 的 DB_NAME 决定（本项目用 dachuang，默认值也是它）；
  · 用 pydantic-settings 读取仓库根目录 .env 里的 DB_USER / DB_PASSWORD / DB_HOST /
    DB_PORT / DB_NAME / ECHO_SQL / API_KEY；
  · database_url 属性拼出异步连接串 postgresql+asyncpg://...（密码用 quote_plus 转义）；
  · get_settings() 带 lru_cache，整个进程只读一次 .env。

谁用它：core/database.py 建引擎、app.py。"""
from functools import lru_cache
from pathlib import Path
from urllib.parse import quote_plus

from pydantic_settings import BaseSettings, SettingsConfigDict

# src/backend/core/config.py -> 仓库根目录
BASE_DIR = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    API_KEY: str = ""          # 以后调用大模型的密钥，先留空占位

    DB_USER: str = "postgres"
    DB_PASSWORD: str = ""
    DB_HOST: str = "127.0.0.1"
    DB_PORT: int = 5432
    DB_NAME: str = "dachuang"
    ECHO_SQL: bool = False     # True 时把 SQL 打到控制台，调试用

    @property
    def database_url(self) -> str:
        """异步连接串：驱动为 asyncpg（同步的 postgresql+psycopg2 不能配 AsyncEngine）。"""
        # 密码含 @ : / 等字符时必须转义，否则 URL 解析会出错
        return (
            f"postgresql+asyncpg://{self.DB_USER}:{quote_plus(self.DB_PASSWORD)}"
            f"@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
        )


@lru_cache
def get_settings() -> Settings:
    """进程内缓存，避免每个请求重复读 .env。"""
    return Settings()
