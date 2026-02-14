# TrustTunnel VPN Telegram Bot

Телеграм-бот на Python + Aiogram 3 с PostgreSQL для VPN подписок (TrustTunnel).

## Установка

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Настройка

1. Скопируйте `.env.example` в `.env`
2. Укажите `BOT_TOKEN` (получить у [@BotFather](https://t.me/BotFather))
3. Укажите `ADMIN_USERNAME` (для поддержки, без @)
4. Укажите `DATABASE_URL` для PostgreSQL

Для оплаты Telegram Stars — настройте в BotFather: `/mybots` → Payments → Telegram Stars.

## Запуск

```bash
python main.py
```

## Архитектура

```
a5vpnbot/
├── main.py              # Точка входа
├── config.py            # Конфигурация из .env
├── bot/
│   ├── main.py          # Bot, Dispatcher, polling, scheduler
│   ├── handlers/        # Обработчики
│   │   ├── start.py     # /start, главное меню (Reply)
│   │   ├── connect.py   # Тарифы, Invoice, успешная оплата
│   │   ├── setup.py     # Как настроить (iOS/Android/Desktop)
│   │   └── profile.py   # Показать/обновить ключ
│   ├── keyboards/       # Reply и Inline клавиатуры
│   ├── database/        # PostgreSQL (users, payments)
│   ├── services/        # TrustTunnel API (заглушка)
│   └── tasks.py         # Фоновые задачи (истечение подписки)
├── .env.example
└── requirements.txt
```

## Меню бота

- **⚡ Подключить / Продлить** — выбор тарифа (1/3/12 мес), оплата Stars
- **👤 Мой профиль** — ID, статус, трафик, ключ
- **📚 Как настроить?** — инструкции для iOS/Android/Desktop + копировать ключ
- **🆘 Поддержка** — ссылка на оператора
