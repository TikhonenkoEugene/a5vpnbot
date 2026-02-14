"""Reply-клавиатура главного меню."""

from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


def get_main_menu_keyboard() -> ReplyKeyboardMarkup:
    """Главное меню (Reply Keyboard — всегда внизу)."""
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="⚡ Подключить / Продлить")],
            [KeyboardButton(text="👤 Мой профиль")],
            [KeyboardButton(text="📚 Как настроить?")],
            [KeyboardButton(text="🆘 Поддержка")],
        ],
        resize_keyboard=True,
        is_persistent=True,
    )
