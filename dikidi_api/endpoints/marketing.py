"""Маркетинг. Async + Sync."""
from __future__ import annotations

from typing import Any

from .._endpoint import AsyncBaseEndpoint, SyncBaseEndpoint


class AsyncMarketingEndpoint(AsyncBaseEndpoint):
    async def get_mailing(self) -> dict[str, Any]:
        return await self._get(f"/en/owner/ajax/mailing/index/?company={self.company_id}")

    async def get_reviews(self) -> dict[str, Any]:
        return await self._get(f"/en/owner/ajax/reviews/filter/?company={self.company_id}")

    async def get_retention(self) -> dict[str, Any]:
        return await self._get(f"/en/owner/ajax/retention/filter/?company={self.company_id}")

    async def get_season_tickets(self) -> dict[str, Any]:
        return await self._get(f"/en/owner/ajax/seasonTickets/page?company={self.company_id}")

    async def get_certificates(self) -> dict[str, Any]:
        return await self._get(
            f"/en/owner/ajax/certificates/templates/?company={self.company_id}",
        )

    async def get_tips(self) -> dict[str, Any]:
        return await self._get(f"/en/owner/ajax/tips/?company={self.company_id}")

    async def get_fines(self) -> dict[str, Any]:
        return await self._get(f"/en/owner/ajax/fines/?company={self.company_id}")

    async def get_ats(self) -> dict[str, Any]:
        return await self._get(f"/en/owner/ajax/ats/filter/?company={self.company_id}")

    async def get_sms_ready_messages(self) -> dict[str, Any]:
        return await self._get(
            f"/owner/ajax/sms/manual_ready_to_send_messages/?company={self.company_id}",
        )


class SyncMarketingEndpoint(SyncBaseEndpoint):
    def get_mailing(self) -> dict[str, Any]:
        return self._get(f"/en/owner/ajax/mailing/index/?company={self.company_id}")

    def get_reviews(self) -> dict[str, Any]:
        return self._get(f"/en/owner/ajax/reviews/filter/?company={self.company_id}")

    def get_retention(self) -> dict[str, Any]:
        return self._get(f"/en/owner/ajax/retention/filter/?company={self.company_id}")

    def get_season_tickets(self) -> dict[str, Any]:
        return self._get(f"/en/owner/ajax/seasonTickets/page?company={self.company_id}")

    def get_certificates(self) -> dict[str, Any]:
        return self._get(
            f"/en/owner/ajax/certificates/templates/?company={self.company_id}",
        )

    def get_tips(self) -> dict[str, Any]:
        return self._get(f"/en/owner/ajax/tips/?company={self.company_id}")

    def get_fines(self) -> dict[str, Any]:
        return self._get(f"/en/owner/ajax/fines/?company={self.company_id}")

    def get_ats(self) -> dict[str, Any]:
        return self._get(f"/en/owner/ajax/ats/filter/?company={self.company_id}")

    def get_sms_ready_messages(self) -> dict[str, Any]:
        return self._get(
            f"/owner/ajax/sms/manual_ready_to_send_messages/?company={self.company_id}",
        )
