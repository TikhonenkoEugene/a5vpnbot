"""Обработчики команд и сообщений."""

from aiogram import Router

from .start import router as start_router, set_admin_username
from .connect import router as connect_router
from .setup import router as setup_router
from .profile import router as profile_router


def setup_routers(admin_username: str = "admin") -> Router:
    """Регистрация всех роутеров."""
    set_admin_username(admin_username)
    root_router = Router()
    root_router.include_router(start_router)
    root_router.include_router(connect_router)
    root_router.include_router(setup_router)
    root_router.include_router(profile_router)
    return root_router
