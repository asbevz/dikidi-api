"""Финансы. Async + Sync."""
from __future__ import annotations

from typing import Any

from .._endpoint import AsyncBaseEndpoint, SyncBaseEndpoint


class AsyncFinanceEndpoint(AsyncBaseEndpoint):
    async def get_bonuses(self) -> dict[str, Any]:
        return await self._get(f"/en/owner/ajax/bonuses/filter/?company={self.company_id}")

    async def get_payment_filter(self) -> dict[str, Any]:
        return await self._get(f"/en/owner/ajax/payment/filter/?company={self.company_id}")

    async def get_payroll(self) -> dict[str, Any]:
        return await self._get(f"/en/owner/ajax/payroll/index/?company={self.company_id}")

    async def get_salary_settlements(self) -> dict[str, Any]:
        return await self._get(
            f"/en/owner/ajax/salaryMutualSettlements/page/?company={self.company_id}",
        )

    async def get_salary_sheets(self) -> dict[str, Any]:
        return await self._get(
            f"/en/owner/ajax/salarySheets/page/?company={self.company_id}",
        )

    async def get_salary_schemes(self) -> dict[str, Any]:
        return await self._get(
            f"/en/owner/ajax/salarySchemes/index/?company={self.company_id}",
        )


class SyncFinanceEndpoint(SyncBaseEndpoint):
    def get_bonuses(self) -> dict[str, Any]:
        return self._get(f"/en/owner/ajax/bonuses/filter/?company={self.company_id}")

    def get_payment_filter(self) -> dict[str, Any]:
        return self._get(f"/en/owner/ajax/payment/filter/?company={self.company_id}")

    def get_payroll(self) -> dict[str, Any]:
        return self._get(f"/en/owner/ajax/payroll/index/?company={self.company_id}")

    def get_salary_settlements(self) -> dict[str, Any]:
        return self._get(
            f"/en/owner/ajax/salaryMutualSettlements/page/?company={self.company_id}",
        )

    def get_salary_sheets(self) -> dict[str, Any]:
        return self._get(
            f"/en/owner/ajax/salarySheets/page/?company={self.company_id}",
        )

    def get_salary_schemes(self) -> dict[str, Any]:
        return self._get(
            f"/en/owner/ajax/salarySchemes/index/?company={self.company_id}",
        )
