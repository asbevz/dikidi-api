"""Профиль, чат, уведомления. Async + Sync."""
from __future__ import annotations

from typing import Any

from .._endpoint import AsyncBaseEndpoint, SyncBaseEndpoint

CHAT_HOST = "https://chat.dikidi.ru"


class AsyncCompanyEndpoint(AsyncBaseEndpoint):
    async def get_profile(self) -> dict[str, Any]:
        return await self._get(f"/en/owner/ajax/profile/index/?company={self.company_id}")

    async def get_permissions(self) -> dict[str, Any]:
        return await self._get(f"/en/owner/ajax/permissions/filter/?company={self.company_id}")

    async def get_notifications(self) -> dict[str, Any]:
        return await self._get(f"/en/owner/ajax/notifications/page/?company={self.company_id}")

    async def get_alerts(self) -> dict[str, Any]:
        return await self._get(f"/en/owner/ajax/alerts/page/?company={self.company_id}")

    async def get_chat_page(self) -> dict[str, Any]:
        return await self._get(f"/en/owner/ajax/chat/page/?company={self.company_id}")

    async def get_chat_unread(self) -> dict[str, Any]:
        return await self._client.request_raw(
            "GET",
            f"{CHAT_HOST}/api/dialogs/unreaded/?interface=owner&company={self.company_id}",
        )

    async def get_online_record_properties(self) -> dict[str, Any]:
        return await self._get(
            f"/en/owner/ajax/propertiesOfOnlineRecord/index/?company={self.company_id}",
        )

    async def get_resources(self) -> dict[str, Any]:
        return await self._get(f"/en/owner/ajax/resources/page/?company={self.company_id}")


class SyncCompanyEndpoint(SyncBaseEndpoint):
    def get_profile(self) -> dict[str, Any]:
        return self._get(f"/en/owner/ajax/profile/index/?company={self.company_id}")

    def get_permissions(self) -> dict[str, Any]:
        return self._get(f"/en/owner/ajax/permissions/filter/?company={self.company_id}")

    def get_notifications(self) -> dict[str, Any]:
        return self._get(f"/en/owner/ajax/notifications/page/?company={self.company_id}")

    def get_alerts(self) -> dict[str, Any]:
        return self._get(f"/en/owner/ajax/alerts/page/?company={self.company_id}")

    def get_chat_page(self) -> dict[str, Any]:
        return self._get(f"/en/owner/ajax/chat/page/?company={self.company_id}")

    def get_chat_unread(self) -> dict[str, Any]:
        return self._client.request_raw(
            "GET",
            f"{CHAT_HOST}/api/dialogs/unreaded/?interface=owner&company={self.company_id}",
        )

    def get_online_record_properties(self) -> dict[str, Any]:
        return self._get(
            f"/en/owner/ajax/propertiesOfOnlineRecord/index/?company={self.company_id}",
        )

    def get_resources(self) -> dict[str, Any]:
        return self._get(f"/en/owner/ajax/resources/page/?company={self.company_id}")
