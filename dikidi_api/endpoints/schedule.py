"""Расписание. Async + Sync."""
from __future__ import annotations

from typing import Any

from .._endpoint import AsyncBaseEndpoint, SyncBaseEndpoint


class AsyncScheduleEndpoint(AsyncBaseEndpoint):
    async def get_page(self) -> dict[str, Any]:
        return await self._get(
            f"/en/owner/ajax/schedule/page/?company={self.company_id}",
        )


class SyncScheduleEndpoint(SyncBaseEndpoint):
    def get_page(self) -> dict[str, Any]:
        return self._get(
            f"/en/owner/ajax/schedule/page/?company={self.company_id}",
        )
