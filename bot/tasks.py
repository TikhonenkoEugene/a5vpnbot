"""Фоновые задачи — проверка подписок и уведомления."""

import logging

from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.interval import IntervalTrigger

from bot.database import get_expired_users, get_users_expiring_soon, set_user_inactive
from bot.services.trusttunnel import TrustTunnelAPI

logger = logging.getLogger(__name__)


async def check_expired_subscriptions(bot):
    """Ежедневная проверка: деактивировать пользователей с истёкшей подпиской."""
    try:
        users = await get_expired_users()
        api = TrustTunnelAPI()
        for user in users:
            if user["uuid"]:
                await api.delete_user(user["uuid"])
            await set_user_inactive(user["user_id"])
            try:
                await bot.send_message(
                    user["user_id"],
                    "❌ Подписка истекла. Продлите VPN, чтобы не остаться без связи.\n\n"
                    "Используйте кнопку «⚡ Подключить / Продлить».",
                )
            except Exception as e:
                logger.warning("Failed to send expiry notice to %s: %s", user["user_id"], e)
    except Exception as e:
        logger.error("Error in check_expired_subscriptions: %s", e)


async def send_expiry_reminders(bot):
    """Уведомление: подписка истекает через 24 часа."""
    try:
        users = await get_users_expiring_soon(hours=24)
        for user in users:
            try:
                await bot.send_message(
                    user["user_id"],
                    "⏰ Напоминание: ваша подписка истекает через 24 часа.\n\n"
                    "Продлите VPN, чтобы не остаться без связи — «⚡ Подключить / Продлить».",
                )
            except Exception as e:
                logger.warning("Failed to send reminder to %s: %s", user["user_id"], e)
    except Exception as e:
        logger.error("Error in send_expiry_reminders: %s", e)


def setup_scheduler(bot) -> AsyncIOScheduler:
    """Настройка планировщика фоновых задач."""
    scheduler = AsyncIOScheduler()

    # Ежедневная проверка истёкших подписок (каждые 24 часа)
    scheduler.add_job(
        check_expired_subscriptions,
        IntervalTrigger(hours=24),
        args=[bot],
        id="check_expired",
    )

    # Уведомления об истечении через 24ч (каждые 12 часов)
    scheduler.add_job(
        send_expiry_reminders,
        IntervalTrigger(hours=12),
        args=[bot],
        id="expiry_reminders",
    )

    return scheduler
