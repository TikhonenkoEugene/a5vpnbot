"""Клавиатуры бота."""

from .main import get_main_menu_keyboard
from .inline import (
    get_tariff_keyboard,
    get_profile_keyboard,
    get_device_keyboard,
    get_support_keyboard,
)

__all__ = [
    "get_main_menu_keyboard",
    "get_tariff_keyboard",
    "get_profile_keyboard",
    "get_device_keyboard",
    "get_support_keyboard",
]
