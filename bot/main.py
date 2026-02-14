"""Инициализация и запуск бота."""

import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

from bot.database import init_db, close_db, init_tables
from bot.handlers import setup_routers
from bot.tasks import setup_scheduler

from config import Config

logger = logging.getLogger(__name__)


async def on_startup(bot: Bot, config: Config) -> None:
    """Действия при старте бота."""
    pool = await init_db(config.database_url)
    await init_tables(pool)
    logger.info("Database connected")


async def on_shutdown(bot: Bot) -> None:
    """Действия при остановке бота."""
    await close_db()
    logger.info("Database disconnected")


async def main() -> None:
    """Точка входа."""
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )

    config = Config.from_env()
    if not config.bot_token:
        raise ValueError("BOT_TOKEN is not set")

    bot = Bot(
        token=config.bot_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher()

    scheduler = setup_scheduler(bot)

    async def _startup() -> None:
        await on_startup(bot, config)
        scheduler.start()
        logger.info("Scheduler started")

    async def _shutdown() -> None:
        scheduler.shutdown(wait=False)
        await on_shutdown(bot)

    dp.startup.register(_startup)
    dp.shutdown.register(_shutdown)

    dp.include_router(setup_routers(config.admin_username))

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
