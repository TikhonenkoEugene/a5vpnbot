"""Репозиторий для работы с users и payments."""

from datetime import datetime
from typing import Optional

import asyncpg

from .connection import get_pool


async def get_or_create_user(user_id: int, username: Optional[str] = None) -> asyncpg.Record:
    """Получить или создать пользователя."""
    pool = get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow(
            "SELECT * FROM users WHERE user_id = $1",
            user_id,
        )
        if row:
            return row
        await conn.execute(
            """
            INSERT INTO users (user_id, username, is_active)
            VALUES ($1, $2, FALSE)
            ON CONFLICT (user_id) DO NOTHING
            """,
            user_id,
            username,
        )
        return await conn.fetchrow("SELECT * FROM users WHERE user_id = $1", user_id)


async def update_user_subscription(
    user_id: int,
    uuid: str,
    subscription_end: datetime,
    is_active: bool = True,
) -> None:
    """Обновить подписку пользователя."""
    pool = get_pool()
    async with pool.acquire() as conn:
        await conn.execute(
            """
            UPDATE users
            SET uuid = $1, subscription_end = $2, is_active = $3
            WHERE user_id = $4
            """,
            uuid,
            subscription_end,
            is_active,
            user_id,
        )


async def set_user_inactive(user_id: int) -> None:
    """Деактивировать пользователя."""
    pool = get_pool()
    async with pool.acquire() as conn:
        await conn.execute(
            "UPDATE users SET is_active = FALSE WHERE user_id = $1",
            user_id,
        )


async def add_payment(tx_id: str, user_id: int, amount: int, status: str = "paid") -> None:
    """Добавить запись об оплате."""
    pool = get_pool()
    async with pool.acquire() as conn:
        await conn.execute(
            """
            INSERT INTO payments (tx_id, user_id, amount, status)
            VALUES ($1, $2, $3, $4)
            ON CONFLICT (tx_id) DO UPDATE SET status = $4
            """,
            tx_id,
            user_id,
            amount,
            status,
        )


async def get_users_expiring_soon(hours: int = 24) -> list[asyncpg.Record]:
    """Получить пользователей, у которых подписка истекает в течение N часов."""
    pool = get_pool()
    async with pool.acquire() as conn:
        return await conn.fetch(
            """
            SELECT * FROM users
            WHERE is_active AND subscription_end IS NOT NULL
            AND subscription_end > CURRENT_TIMESTAMP
            AND subscription_end < CURRENT_TIMESTAMP + $1 * interval '1 hour'
            """,
            hours,
        )


async def get_expired_users() -> list[asyncpg.Record]:
    """Получить пользователей с истёкшей подпиской."""
    pool = get_pool()
    async with pool.acquire() as conn:
        return await conn.fetch(
            """
            SELECT * FROM users
            WHERE is_active AND subscription_end < CURRENT_TIMESTAMP
            """,
        )
