"""
Оплата Telegram Stars — логика в 3 шага:

1. Выставление счёта (Invoice)
   Пользователь нажимает тариф → send_invoice(currency="XTR", provider_token="").
   Telegram показывает окно оплаты звёздами.

2. Подтверждение перед оплатой (pre_checkout_query)
   Telegram спрашивает бота: «Готов принять оплату?» → answer(ok=True).

3. Успешная оплата (message.successful_payment)
   Деньги пришли → генерируем ключ через TrustTunnel API, сохраняем в БД, выдаём юзеру.
"""

from aiogram import Router, F
from aiogram.types import CallbackQuery, LabeledPrice, Message, PreCheckoutQuery

from bot.database import (
    get_or_create_user,
    update_user_subscription,
    add_payment,
)
from bot.keyboards import get_main_menu_keyboard
from bot.services.trusttunnel import TrustTunnelAPI

router = Router(name="connect")


# --- 1. Выставление счёта (Invoice) ---

@router.callback_query(F.data.startswith("tariff:"))
async def tariff_selected(callback: CallbackQuery) -> None:
    """Юзер выбрал тариф → отправляем Invoice (Telegram Stars)."""
    parts = callback.data.split(":")
    if len(parts) < 3:
        await callback.answer("Ошибка")
        return

    months = int(parts[1])
    amount_stars = int(parts[2])

    await callback.message.answer_invoice(
        title=f"TrustTunnel VPN — {months} мес.",
        description="Скоростной доступ, безлимитный трафик, без логов.",
        payload=f"tariff:{months}:{callback.from_user.id}",  # Уникальный ID покупки (вернётся в successful_payment)
        provider_token="",  # Для Stars оставляем пустым
        currency="XTR",  # Код валюты Telegram Stars
        prices=[LabeledPrice(label=f"Подписка {months} мес.", amount=amount_stars)],  # 150 / 400 / 1200 звёзд
    )
    await callback.answer()


# --- 2. Подтверждение перед оплатой ---

@router.pre_checkout_query()
async def process_pre_checkout(pre_checkout: PreCheckoutQuery) -> None:
    """Telegram спрашивает: «Готов принять деньги?» — подтверждаем."""
    await pre_checkout.answer(ok=True)


# --- 3. Успешная оплата → выдача товара ---

@router.message(F.successful_payment)
async def process_successful_payment(message: Message) -> None:
    """
    Деньги пришли. Тут логика:
    1. Генерируем ключ через API TrustTunnel (или продлеваем подписку).
    2. Сохраняем/обновляем юзера в БД.
    3. Отправляем ключ в чат (можно копировать по клику).
    """
    payment = message.successful_payment
    if not payment:
        return

    payload = payment.invoice_payload  # Наш payload: "tariff:months:user_id"
    parts = payload.split(":")
    if len(parts) < 3:
        await message.answer("Ошибка обработки оплаты.")
        return

    months = int(parts[1])
    user_id = int(parts[2])
    tx_id = payment.telegram_payment_charge_id
    amount = payment.total_amount

    # 1. Юзер в БД (нужно до записи платежа из-за FK)
    await get_or_create_user(user_id, message.from_user.username if message.from_user else None)

    # 2. Сохраняем платёж
    await add_payment(tx_id, user_id, amount, "paid")

    # 3. Генерируем ключ через API TrustTunnel и сохраняем подписку
    api = TrustTunnelAPI()
    result = await api.create_or_extend_user(user_id, months)

    if result:
        await update_user_subscription(
            user_id=user_id,
            uuid=result["uuid"],
            subscription_end=result["subscription_end"],
            is_active=True,
        )
        key = result.get("subscription_url") or result.get("key", "")

        await message.answer(
            f"✅ Оплата прошла успешно!\n\n"
            f"Вот твой ключ (жми, чтобы скопировать):\n<code>{key}</code>\n\n"
            f"Инструкции — в меню «📚 Как настроить?»",
            reply_markup=get_main_menu_keyboard(),
        )
    else:
        await message.answer(
            "Оплата зачислена. Ключ будет выдан вручную — напишите в поддержку.",
            reply_markup=get_main_menu_keyboard(),
        )
