"""Подключение к PostgreSQL через asyncpg."""

import asyncpg
from typing import Optional

_pool: Optional[asyncpg.Pool] = None


async def init_db(database_url: str) -> asyncpg.Pool:
    """Инициализация пула соединений с PostgreSQL."""
    global _pool
    _pool = await asyncpg.create_pool(
        database_url,
        min_size=5,
        max_size=20,
        command_timeout=60,
    )
    return _pool


async def close_db() -> None:
    """Закрытие пула соединений."""
    global _pool
    if _pool:
        await _pool.close()
        _pool = None


def get_pool() -> asyncpg.Pool:
    """Получение пула соединений. Вызывать после init_db."""
    if _pool is None:
        raise RuntimeError("Database pool not initialized. Call init_db() first.")
    return _pool
