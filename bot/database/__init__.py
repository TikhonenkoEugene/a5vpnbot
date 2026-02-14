"""Модуль работы с базой данных."""

from .connection import get_pool, init_db, close_db
from .models import init_tables
from .repository import (
    get_or_create_user,
    update_user_subscription,
    set_user_inactive,
    add_payment,
    get_users_expiring_soon,
    get_expired_users,
)

__all__ = [
    "get_pool",
    "init_db",
    "close_db",
    "init_tables",
    "get_or_create_user",
    "update_user_subscription",
    "set_user_inactive",
    "add_payment",
    "get_users_expiring_soon",
    "get_expired_users",
]
