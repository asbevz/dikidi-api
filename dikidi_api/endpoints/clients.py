"""Клиенты. Async + Sync."""
from __future__ import annotations

from typing import Any
from urllib.parse import urlencode

from .._endpoint import AsyncBaseEndpoint, SyncBaseEndpoint


class AsyncClientsEndpoint(AsyncBaseEndpoint):
    """Async — клиенты."""

    async def get_filter(self) -> dict[str, Any]:
        return await self._get(
            f"/en/owner/ajax/clients/filter/?company={self.company_id}",
        )

    async def find(self, query: str) -> dict[str, Any]:
        return await self._post(
            f"/en/owner/ajax/clients/find/?company={self.company_id}",
            data=urlencode({"query": query}),
        )

    async def get_data_on_load(
        self,
        clients_ids: list[int | str],
        *,
        new_begin: str | None = None,
        new_end: str | None = None,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "company": self.company_id,
            "clients_id[]": clients_ids,
        }
        if new_begin:
            payload["new_begin"] = new_begin
        if new_end:
            payload["new_end"] = new_end
        return await self._post(
            "/en/owner/ajax/clients/dataOnLoad/",
            data=urlencode(payload, doseq=True),
        )


class SyncClientsEndpoint(SyncBaseEndpoint):
    """Sync — клиенты."""

    def get_filter(self) -> dict[str, Any]:
        return self._get(
            f"/en/owner/ajax/clients/filter/?company={self.company_id}",
        )

    def find(self, query: str) -> dict[str, Any]:
        return self._post(
            f"/en/owner/ajax/clients/find/?company={self.company_id}",
            data=urlencode({"query": query}),
        )

    def get_data_on_load(
        self,
        clients_ids: list[int | str],
        *,
        new_begin: str | None = None,
        new_end: str | None = None,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "company": self.company_id,
            "clients_id[]": clients_ids,
        }
        if new_begin:
            payload["new_begin"] = new_begin
        if new_end:
            payload["new_end"] = new_end
        return self._post(
            "/en/owner/ajax/clients/dataOnLoad/",
            data=urlencode(payload, doseq=True),
        )
