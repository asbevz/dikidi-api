"""Базовые классы для endpoint'ов (async + sync)."""
from __future__ import annotations

from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    from .client import AsyncDikidiClient, SyncDikidiClient


class BaseEndpoint:
    """Базовый класс для endpoint'ов — общие свойства.

    Наследники: AsyncBaseEndpoint, SyncBaseEndpoint.
    """

    def __init__(self, client: Any) -> None:
        self._client = client

    @property
    def company_id(self) -> int:
        return self._client.company_id


class AsyncBaseEndpoint(BaseEndpoint):
    """Для async-клиента — методы возвращают корутины."""

    async def _get(self, path: str, **kwargs: Any) -> dict[str, Any]:
        return await self._client.get(path, **kwargs)

    async def _post(self, path: str, **kwargs: Any) -> dict[str, Any]:
        return await self._client.post(path, **kwargs)


class SyncBaseEndpoint(BaseEndpoint):
    """Для sync-клиента — методы синхронные."""

    def _get(self, path: str, **kwargs: Any) -> dict[str, Any]:
        return self._client.get(path, **kwargs)

    def _post(self, path: str, **kwargs: Any) -> dict[str, Any]:
        return self._client.post(path, **kwargs)
