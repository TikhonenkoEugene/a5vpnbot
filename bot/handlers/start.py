"""Стартовый экран и главное меню."""

from datetime import datetime

from aiogram import Router, F
from aiogram.types import Message

from bot.database import get_or_create_user, get_pool
from bot.keyboards import get_main_menu_keyboard, get_tariff_keyboard
from bot.keyboards.inline import get_device_keyboard, get_profile_keyboard, get_support_keyboard

router = Router(name="start")

# Храним config (устанавливается при setup)
_admin_username = "admin"


def set_admin_username(username: str) -> None:
    global _admin_username
    _admin_username = username


def _format_status(user) -> str:
    """Форматирование статуса пользователя."""
    if not user.get("is_active") or not user.get("subscription_end"):
        return "Не активен"
    end = user["subscription_end"]
    if isinstance(end, datetime):
        end_str = end.strftime("%d.%m.%Y")
    else:
        end_str = str(end)
    return f"Активен до {end_str}"


@router.message(F.text == "/start")
async def cmd_start(message: Message) -> None:
    """Стартовый экран TrustTunnel VPN + главное меню (Reply-кнопки внизу)."""
    user = message.from_user
    if not user:
        return

    status = "Не активен"
    try:
        db_user = await get_or_create_user(user.id, user.username)
        status = _format_status(db_user)
    except Exception:
        pass  # БД недоступна — показываем меню с заглушкой статуса

    text = (
        f"Привет, {user.first_name or 'друг'}! Это TrustTunnel VPN 🛡️.\n\n"
        "Мы не храним логи, обходим блокировки и работаем на скорости до 1 Гбит/с.\n\n"
        f"🎁 Твой статус: {status}\n\n"
        "👇 Выбери действие:"
    )

    await message.answer(text, reply_markup=get_main_menu_keyboard())


# Главное меню — Reply кнопки
@router.message(F.text == "⚡ Подключить / Продлить")
async def connect_handler(message: Message) -> None:
    """Подключить / Продлить — выбор тарифа."""
    text = "Выбери тариф:"
    await message.answer(text, reply_markup=get_tariff_keyboard())


@router.message(F.text == "👤 Мой профиль")
async def profile_handler(message: Message) -> None:
    """Мой профиль — ID, статус, трафик, ключ."""
    user_id = message.from_user.id if message.from_user else 0
    try:
        pool = get_pool()
        async with pool.acquire() as conn:
            row = await conn.fetchrow("SELECT * FROM users WHERE user_id = $1", user_id)
    except Exception:
        row = None

    if not row:
        text = (
            f"<b>👤 Мой профиль</b>\n\n"
            f"ID: <code>{user_id}</code>\n"
            "Статус: ❌ Не активен\n"
            "Трафик: —\n"
            "Мой ключ: Нет ключа\n\n"
            "Подключись по кнопке «⚡ Подключить / Продлить»."
        )
        await message.answer(text, reply_markup=get_profile_keyboard(has_key=False))
        return

    is_active = row["is_active"]
    sub_end = row["subscription_end"]
    uuid_val = row["uuid"]

    status = "✅ Активен" if is_active else "❌ Не активен"
    sub_text = sub_end.strftime("%d.%m.%Y") if sub_end else "—"
    traffic = "15 GB / ∞"  # TODO: из TrustTunnel API
    key_preview = "••••••••••••" if uuid_val else "Нет ключа"

    text = (
        f"<b>👤 Мой профиль</b>\n\n"
        f"ID: <code>{row['user_id']}</code>\n"
        f"Статус: {status} до {sub_text}\n"
        f"Трафик: {traffic}\n"
        f"Мой ключ: {key_preview}"
    )

    await message.answer(text, reply_markup=get_profile_keyboard(has_key=bool(uuid_val)))


@router.message(F.text == "📚 Как настроить?")
async def setup_handler(message: Message) -> None:
    """Как настроить — выбор устройства."""
    text = "Выбери устройство для инструкции:"
    await message.answer(text, reply_markup=get_device_keyboard())


@router.message(F.text == "🆘 Поддержка")
async def support_handler(message: Message) -> None:
    """Поддержка."""
    text = f"Если возникли проблемы, напишите нам: @{_admin_username}"
    await message.answer(text, reply_markup=get_support_keyboard(_admin_username))
