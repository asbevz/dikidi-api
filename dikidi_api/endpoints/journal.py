"""Журнал записей. Async + Sync."""
from __future__ import annotations

from typing import Any
from urllib.parse import urlencode

from .._endpoint import AsyncBaseEndpoint, SyncBaseEndpoint

_JOURNAL_SECTIONS = (
    "masters.info",
    "masters.access",
    "masters.records",
    "masters.schedules",
    "masters.groups",
    "resources.info",
    "resources.access",
    "resources.records",
    "resources.schedules",
    "resources.groups",
)


def _build_payload(
    date_from: str,
    date_to: str,
    sections: tuple[str, ...] | list[str] | None = None,
    **overrides: str | None,
) -> str:
    sections = sections or _JOURNAL_SECTIONS
    payload: dict[str, Any] = {"request[get][]": list(sections)}
    payload["request[options][masters][records][0][date_from]"] = date_from
    payload["request[options][masters][records][0][date_to]"] = date_to
    payload["request[options][masters][schedules][0][date_from]"] = (
        overrides.get("master_schedule_from") or date_from
    )
    payload["request[options][masters][schedules][0][date_to]"] = (
        overrides.get("master_schedule_to") or date_to
    )
    payload["request[options][masters][groups][get]"] = "all"
    payload["request[options][resources][records][0][date_from]"] = date_from
    payload["request[options][resources][records][0][date_to]"] = date_to
    payload["request[options][resources][schedules][0][date_from]"] = (
        overrides.get("resource_schedule_from") or date_from
    )
    payload["request[options][resources][schedules][0][date_to]"] = (
        overrides.get("resource_schedule_to") or date_to
    )
    payload["request[options][resources][groups][get]"] = "all"
    return urlencode(payload, doseq=True)


class AsyncJournalEndpoint(AsyncBaseEndpoint):
    """Async — журнал записей."""

    async def get_api_data(
        self,
        date_from: str,
        date_to: str,
        *,
        sections: tuple[str, ...] | list[str] | None = None,
        **overrides: str | None,
    ) -> dict[str, Any]:
        body = _build_payload(date_from, date_to, sections, **overrides)
        return await self._post(
            f"/en/owner/ajax/journal/api/?company={self.company_id}",
            data=body,
        )

    async def get_page(self) -> dict[str, Any]:
        return await self._get(
            f"/en/owner/ajax/journal/page/?company={self.company_id}",
        )

    async def get_appointments(
        self,
        *,
        start: str | None = None,
        end: str | None = None,
        types: list[int] | None = None,
        accesses: list[int] | None = None,
        client: str = "",
        **params: Any,
    ) -> dict[str, Any]:
        query: dict[str, Any] = {
            "company": self.company_id,
            "client": client,
            "is_system_client": params.get("is_system_client", 0),
            "start": start or "",
            "end": end or "",
            "date_field": params.get("date_field", ""),
            "date_order": params.get("date_order", ""),
            "limit": params.get("limit", 50),
            "offset": params.get("offset", 0),
            "first": 1,
        }
        if types:
            query["types[]"] = types
        if accesses:
            query["accesses[]"] = accesses
        return await self._get(
            "/owner/ajax/journal/appointment_list/", params=query,
        )

    async def get_filters_data(self) -> dict[str, Any]:
        return await self._get(
            f"/owner/ajax/journal/filters_data/?company={self.company_id}",
        )

    async def get_finance_widget_data(self) -> dict[str, Any]:
        return await self._get(
            f"/en/owner/ajax/journal/finance_widget_data/?company={self.company_id}",
        )

    async def get_appointment_config(self) -> dict[str, Any]:
        return await self._get(
            f"/en/owner/ajax/journal/get_appointment_config/?company={self.company_id}",
        )


class SyncJournalEndpoint(SyncBaseEndpoint):
    """Sync — журнал записей."""

    def get_api_data(
        self,
        date_from: str,
        date_to: str,
        *,
        sections: tuple[str, ...] | list[str] | None = None,
        **overrides: str | None,
    ) -> dict[str, Any]:
        body = _build_payload(date_from, date_to, sections, **overrides)
        return self._post(
            f"/en/owner/ajax/journal/api/?company={self.company_id}",
            data=body,
        )

    def get_page(self) -> dict[str, Any]:
        return self._get(
            f"/en/owner/ajax/journal/page/?company={self.company_id}",
        )

    def get_appointments(
        self,
        *,
        start: str | None = None,
        end: str | None = None,
        types: list[int] | None = None,
        accesses: list[int] | None = None,
        client: str = "",
        **params: Any,
    ) -> dict[str, Any]:
        query: dict[str, Any] = {
            "company": self.company_id,
            "client": client,
            "is_system_client": params.get("is_system_client", 0),
            "start": start or "",
            "end": end or "",
            "date_field": params.get("date_field", ""),
            "date_order": params.get("date_order", ""),
            "limit": params.get("limit", 50),
            "offset": params.get("offset", 0),
            "first": 1,
        }
        if types:
            query["types[]"] = types
        if accesses:
            query["accesses[]"] = accesses
        return self._get(
            "/owner/ajax/journal/appointment_list/", params=query,
        )

    def get_filters_data(self) -> dict[str, Any]:
        return self._get(
            f"/owner/ajax/journal/filters_data/?company={self.company_id}",
        )

    def get_finance_widget_data(self) -> dict[str, Any]:
        return self._get(
            f"/en/owner/ajax/journal/finance_widget_data/?company={self.company_id}",
        )

    def get_appointment_config(self) -> dict[str, Any]:
        return self._get(
            f"/en/owner/ajax/journal/get_appointment_config/?company={self.company_id}",
        )
