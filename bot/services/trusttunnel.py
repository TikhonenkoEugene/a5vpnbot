"""TrustTunnel API — обёртка для панели VPN."""

from datetime import datetime, timedelta
from typing import Optional
import uuid as uuid_module


class TrustTunnelAPI:
    """Класс для работы с TrustTunnel API (заглушка)."""

    def __init__(self, api_url: str = "", api_key: str = "") -> None:
        self.api_url = api_url or "https://api.trusttunnel.example"
        self.api_key = api_key

    async def create_or_extend_user(self, tg_user_id: int, months: int) -> Optional[dict]:
        """
        Создать нового пользователя или продлить существующего.
        Возвращает dict с uuid, key, subscription_url, subscription_end.
        """
        # TODO: Реальная интеграция с TrustTunnel API
        # Пример: POST /users, POST /users/{uuid}/extend
        sub_end = datetime.utcnow() + timedelta(days=months * 30)
        uid = str(uuid_module.uuid4())

        return {
            "uuid": uid,
            "key": f"vless://{uid}@server:443?security=reality&sni=google.com&fp=chrome&pbk=...#TrustTunnel",
            "subscription_url": f"https://api.trusttunnel.example/sub/{uid}",
            "subscription_end": sub_end,
        }

    async def delete_user(self, uuid: str) -> bool:
        """Отозвать доступ пользователя."""
        # TODO: Реальная интеграция
        return True

    async def get_subscription_url(self, uuid: str) -> Optional[str]:
        """Получить ссылку-подписку для пользователя."""
        # TODO: Реальная интеграция
        return f"https://api.trusttunnel.example/sub/{uuid}"
