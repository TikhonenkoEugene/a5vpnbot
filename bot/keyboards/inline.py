"""Inline-клавиатуры."""

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.keyboard import InlineKeyboardBuilder


def get_tariff_keyboard() -> InlineKeyboardMarkup:
    """Выбор тарифа для оплаты."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="📅 1 Месяц — 150 ⭐", callback_data="tariff:1:150"),
        InlineKeyboardButton(text="🗓 3 Месяца — 400 ⭐ (Выгодно)", callback_data="tariff:3:400"),
    )
    builder.row(
        InlineKeyboardButton(text="♾ 1 Год — 1200 ⭐", callback_data="tariff:12:1200"),
    )
    return builder.as_markup()


def get_profile_keyboard(has_key: bool = False) -> InlineKeyboardMarkup:
    """Кнопки профиля."""
    builder = InlineKeyboardBuilder()
    if has_key:
        builder.row(
            InlineKeyboardButton(text="🔄 Обновить ключ", callback_data="profile:refresh_key"),
            InlineKeyboardButton(text="🌍 Сменить локацию", callback_data="profile:change_location"),
        )
    return builder.as_markup()


def get_device_keyboard() -> InlineKeyboardMarkup:
    """Выбор устройства для инструкции."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="🍏 iOS (iPhone/iPad)", callback_data="setup:ios"),
        InlineKeyboardButton(text="🤖 Android", callback_data="setup:android"),
    )
    builder.row(
        InlineKeyboardButton(text="💻 Windows / Mac", callback_data="setup:desktop"),
    )
    return builder.as_markup()


def get_support_keyboard(admin_username: str) -> InlineKeyboardMarkup:
    """Кнопка поддержки."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="💬 Написать оператору", url=f"https://t.me/{admin_username.lstrip('@')}"),
    )
    return builder.as_markup()


def get_show_key_keyboard() -> InlineKeyboardMarkup:
    """Кнопка показать ключ."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="👁 Показать ключ", callback_data="profile:show_key"),
    )
    return builder.as_markup()


def get_copy_key_keyboard() -> InlineKeyboardMarkup:
    """Кнопка скопировать мой ключ в инструкциях."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="📋 Скопировать мой ключ", callback_data="profile:copy_key"),
    )
    return builder.as_markup()


def get_back_to_devices_keyboard() -> InlineKeyboardMarkup:
    """Назад к выбору устройства."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="⬅️ Назад", callback_data="setup:back"),
    )
    return builder.as_markup()


def get_instruction_keyboard() -> InlineKeyboardMarkup:
    """Клавиатура для инструкций: скопировать ключ + назад."""
    builder = InlineKeyboardBuilder()
    builder.row(
        InlineKeyboardButton(text="📋 Скопировать мой ключ", callback_data="profile:copy_key"),
    )
    builder.row(
        InlineKeyboardButton(text="⬅️ Назад", callback_data="setup:back"),
    )
    return builder.as_markup()
