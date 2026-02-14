"""Обработчик профиля — callback для показа/обновления ключа."""

from aiogram import Router, F
from aiogram.types import CallbackQuery

from bot.database import get_pool
from bot.keyboards import get_profile_keyboard
from bot.keyboards.inline import get_show_key_keyboard

router = Router(name="profile")


@router.callback_query(F.data == "profile:show_key")
async def show_key(callback: CallbackQuery) -> None:
    """Показать ключ (вместо спойлера)."""
    user_id = callback.from_user.id if callback.from_user else 0
    pool = get_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow("SELECT uuid FROM users WHERE user_id = $1", user_id)

    if not row or not row["uuid"]:
        await callback.answer("У тебя ещё нет ключа.", show_alert=True)
        return

    # TODO: Получить полную ссылку из TrustTunnel API
    key = f"vless://{row['uuid']}@server:443?security=reality&sni=google.com&fp=chrome&pbk=...#TrustTunnel"
    await callback.message.edit_text(
        f"<b>🔑 Твой ключ:</b>\n\n<code>{key}</code>\n\nСкопируй по клику.",
        reply_markup=get_profile_keyboard(has_key=True),
    )
    await callback.answer()


@router.callback_query(F.data == "profile:refresh_key")
async def refresh_key(callback: CallbackQuery) -> None:
    """Обновить ключ (если скомпрометирован)."""
    # TODO: Интеграция с TrustTunnel API — перевыпуск ключа
    await callback.answer("Функция в разработке. Напишите в поддержку.", show_alert=True)


@router.callback_query(F.data == "profile:change_location")
async def change_location(callback: CallbackQuery) -> None:
    """Сменить локацию сервера."""
    # TODO: Выбор из нескольких серверов
    await callback.answer("Функция в разработке.", show_alert=True)
