"""
Основной клиент Dikidi API (httpx: async + sync).

Схема работы:
1. POST ``auth.dikidi.ru/ajax/user/auth/``
2. GET ``dikidi.ru/en/owner/journal/?company={id}`` — контекст сессии
3. Все последующие запросы через ту же сессию
"""
from __future__ import annotations

from typing import Any

import httpx

from .endpoints.journal import AsyncJournalEndpoint, SyncJournalEndpoint
from .endpoints.clients import AsyncClientsEndpoint, SyncClientsEndpoint
from .endpoints.schedule import AsyncScheduleEndpoint, SyncScheduleEndpoint
from .endpoints.services import AsyncServicesEndpoint, SyncServicesEndpoint
from .endpoints.finance import AsyncFinanceEndpoint, SyncFinanceEndpoint
from .endpoints.marketing import AsyncMarketingEndpoint, SyncMarketingEndpoint
from .endpoints.company import AsyncCompanyEndpoint, SyncCompanyEndpoint
from .exceptions import AuthError, ApiError

API_HOST = "https://dikidi.ru"
AUTH_HOST = "https://auth.dikidi.ru"
_USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
)


# ── Shared helpers ────────────────────────────────────────────

def _check_response(resp: httpx.Response) -> dict[str, Any]:
    if resp.status_code >= 400:
        raise ApiError(
            f"HTTP {resp.status_code} on {resp.url}",
            status_code=resp.status_code,
            response_body=resp.text[:500],
        )
    return resp.json()


def _build_headers() -> dict[str, str]:
    return {"user-agent": _USER_AGENT}


# ── Async client ─────────────────────────────────────────────


class AsyncDikidiClient:
    """Асинхронный клиент для Dikidi API.

    Usage::

        async with AsyncDikidiClient("login", "password", company_id=12345) as client:
            await client.auth()
            data = await client.journal.get_api_data("2026-06-01", "2026-06-07")
    """

    def __init__(self, login: str, password: str, company_id: int | str) -> None:
        self.login = login
        self.password = password
        self._company_id = int(company_id)

        self._client = httpx.AsyncClient(headers=_build_headers())
        self._auth_ok = False

        self.journal = AsyncJournalEndpoint(self)
        self.clients = AsyncClientsEndpoint(self)
        self.schedule = AsyncScheduleEndpoint(self)
        self.services = AsyncServicesEndpoint(self)
        self.finance = AsyncFinanceEndpoint(self)
        self.marketing = AsyncMarketingEndpoint(self)
        self.company = AsyncCompanyEndpoint(self)

    # ── Context manager ────────────────────────────────────────

    async def __aenter__(self) -> AsyncDikidiClient:
        return self

    async def __aexit__(self, *args: Any) -> None:
        await self._client.aclose()

    async def close(self) -> None:
        await self._client.aclose()

    # ── Properties ─────────────────────────────────────────────

    @property
    def company_id(self) -> int:
        return self._company_id

    # ── Auth ──────────────────────────────────────────────────

    async def auth(self) -> None:
        resp = await self._client.post(
            f"{AUTH_HOST}/ajax/user/auth/",
            data={"number": self.login, "password": self.password},
        )
        payload = resp.json()
        callback = payload.get("callback", [])
        if "sw.auth.complete" not in str(callback):
            raise AuthError(f"Auth failed: {payload}")

        await self._client.get(
            f"{API_HOST}/en/owner/journal/?company={self._company_id}",
        )
        self._auth_ok = True

    # ── HTTP methods ──────────────────────────────────────────

    async def _raw(self, method: str, url: str, **kwargs: Any) -> dict[str, Any]:
        resp = await self._client.request(method, url, **kwargs)
        return _check_response(resp)

    async def get(self, path: str, **kwargs: Any) -> dict[str, Any]:
        kwargs.setdefault("headers", {})["x-requested-with"] = "XMLHttpRequest"
        return await self._raw("GET", f"{API_HOST}{path}", **kwargs)

    async def post(
        self,
        path: str,
        data: dict[str, Any] | str | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]:
        headers = kwargs.setdefault("headers", {})
        headers["x-requested-with"] = "XMLHttpRequest"
        headers["referer"] = f"{API_HOST}/en/owner/journal/?company={self._company_id}"

        if isinstance(data, str):
            headers.setdefault(
                "content-type",
                "application/x-www-form-urlencoded; charset=UTF-8",
            )
            kwargs["content"] = data
        else:
            kwargs["data"] = data
        return await self._raw("POST", f"{API_HOST}{path}", **kwargs)

    async def request_raw(
        self, method: str, url: str, **kwargs: Any,
    ) -> dict[str, Any]:
        return await self._raw(method, url, **kwargs)


# ── Sync client ──────────────────────────────────────────────


class SyncDikidiClient:
    """Синхронный клиент для Dikidi API.

    Usage::

        with SyncDikidiClient("login", "password", company_id=12345) as client:
            client.auth()
            data = client.journal.get_api_data("2026-06-01", "2026-06-07")
    """

    def __init__(self, login: str, password: str, company_id: int | str) -> None:
        self.login = login
        self.password = password
        self._company_id = int(company_id)

        self._client = httpx.Client(headers=_build_headers())
        self._auth_ok = False

        self.journal = SyncJournalEndpoint(self)
        self.clients = SyncClientsEndpoint(self)
        self.schedule = SyncScheduleEndpoint(self)
        self.services = SyncServicesEndpoint(self)
        self.finance = SyncFinanceEndpoint(self)
        self.marketing = SyncMarketingEndpoint(self)
        self.company = SyncCompanyEndpoint(self)

    # ── Context manager ────────────────────────────────────────

    def __enter__(self) -> SyncDikidiClient:
        return self

    def __exit__(self, *args: Any) -> None:
        self._client.close()

    def close(self) -> None:
        self._client.close()

    # ── Properties ─────────────────────────────────────────────

    @property
    def company_id(self) -> int:
        return self._company_id

    # ── Auth ──────────────────────────────────────────────────

    def auth(self) -> None:
        resp = self._client.post(
            f"{AUTH_HOST}/ajax/user/auth/",
            data={"number": self.login, "password": self.password},
        )
        payload = resp.json()
        callback = payload.get("callback", [])
        if "sw.auth.complete" not in str(callback):
            raise AuthError(f"Auth failed: {payload}")

        self._client.get(
            f"{API_HOST}/en/owner/journal/?company={self._company_id}",
        )
        self._auth_ok = True

    # ── HTTP methods ──────────────────────────────────────────

    def _raw(self, method: str, url: str, **kwargs: Any) -> dict[str, Any]:
        resp = self._client.request(method, url, **kwargs)
        return _check_response(resp)

    def get(self, path: str, **kwargs: Any) -> dict[str, Any]:
        kwargs.setdefault("headers", {})["x-requested-with"] = "XMLHttpRequest"
        return self._raw("GET", f"{API_HOST}{path}", **kwargs)

    def post(
        self,
        path: str,
        data: dict[str, Any] | str | None = None,
        **kwargs: Any,
    ) -> dict[str, Any]:
        headers = kwargs.setdefault("headers", {})
        headers["x-requested-with"] = "XMLHttpRequest"
        headers["referer"] = f"{API_HOST}/en/owner/journal/?company={self._company_id}"

        if isinstance(data, str):
            headers.setdefault(
                "content-type",
                "application/x-www-form-urlencoded; charset=UTF-8",
            )
            kwargs["content"] = data
        else:
            kwargs["data"] = data
        return self._raw("POST", f"{API_HOST}{path}", **kwargs)

    def request_raw(self, method: str, url: str, **kwargs: Any) -> dict[str, Any]:
        return self._raw(method, url, **kwargs)
