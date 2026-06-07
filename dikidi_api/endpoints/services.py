"""Услуги и мастера. Async + Sync."""
from __future__ import annotations

from typing import Any

from .._endpoint import AsyncBaseEndpoint, SyncBaseEndpoint


class AsyncServicesEndpoint(AsyncBaseEndpoint):
    async def get_filter(self) -> dict[str, Any]:
        return await self._get(
            f"/en/owner/ajax/services/filter/?company={self.company_id}",
        )

    async def get_masters(self) -> dict[str, Any]:
        return await self._get(
            f"/en/owner/ajax/masters/filter/?company={self.company_id}",
        )


class SyncServicesEndpoint(SyncBaseEndpoint):
    def get_filter(self) -> dict[str, Any]:
        return self._get(
            f"/en/owner/ajax/services/filter/?company={self.company_id}",
        )

    def get_masters(self) -> dict[str, Any]:
        return self._get(
            f"/en/owner/ajax/masters/filter/?company={self.company_id}",
        )
