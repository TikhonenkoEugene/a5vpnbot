"""Обработчик раздела «Как настроить?»."""

from aiogram import Router, F
from aiogram.types import CallbackQuery, Message

from bot.database import get_pool
from bot.keyboards.inline import get_device_keyboard, get_instruction_keyboard

router = Router(name="setup")

INSTRUCTIONS = {
    "ios": (
        "<b>🍏 iOS (iPhone/iPad)</b>\n\n"
        "1. Установи V2Box или Streisand из App Store.\n"
        "2. Добавь ключ подписки (скопируй кнопкой ниже).\n"
        "3. Включи VPN в настройках.\n\n"
        "📱 App Store: <a href='https://apps.apple.com/'>V2Box</a>"
    ),
    "android": (
        "<b>🤖 Android</b>\n\n"
        "1. Установи Hiddify или v2rayNG.\n"
        "2. Добавь ключ подписки (скопируй кнопкой ниже).\n"
        "3. Запусти подключение.\n\n"
        "📥 APK / Google Play: Hiddify"
    ),
    "desktop": (
        "<b>💻 Windows / Mac</b>\n\n"
        "1. Скачай Hiddify Desktop.\n"
        "2. Импортируй ключ подписки (скопируй кнопкой ниже).\n"
        "3. Включи туннель.\n\n"
        "🌐 <a href='https://github.com/hiddify'>Hiddify Desktop</a>"
    ),
}


@router.callback_query(F.data.startswith("setup:"))
async def setup_device(callback: CallbackQuery) -> None:
    """Выбор устройства для инструкции."""
    device = callback.data.split(":")[1]

    if device == "back":
        text = "Выбери устройство для инструкции:"
        await callback.message.edit_text(text, reply_markup=get_device_keyboard())
        await callback.answer()
        return

    text = INSTRUCTIONS.get(device, "Инструкция не найдена.")
    markup = get_instruction_keyboard()
    await callback.message.edit_text(text, reply_markup=markup)
    await callback.answer()


@router.callback_query(F.data == "profile:copy_key")
async def copy_key_in_instruction(callback: CallbackQuery) -> None:
    """Скопировать мой ключ (из инструкции)."""
    user_id = callback.from_user.id if callback.from_user else 0
    pool = get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow("SELECT uuid, subscription_end FROM users WHERE user_id = $1", user_id)

    if not row or not row["uuid"]:
        await callback.answer("У тебя ещё нет ключа. Подключись сначала!", show_alert=True)
        return

    # TODO: получить полную ссылку подписки из TrustTunnel API
    key = f"vless://{row['uuid']}@server:443?...#TrustTunnel"  # Заглушка
    await callback.answer(f"Ключ: {key[:50]}... (скопируй из профиля)", show_alert=False)
