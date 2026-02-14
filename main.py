"""Точка входа в приложение."""

import asyncio

from bot.main import main

if __name__ == "__main__":
    print("TrustTunnel VPN Bot — запуск...")
    asyncio.run(main())
