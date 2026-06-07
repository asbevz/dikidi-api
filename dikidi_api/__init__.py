"""
dikidi-api — Python библиотека для Dikidi (салоны красоты).

Два клиента:
    AsyncDikidiClient — async/await (httpx.AsyncClient)
    SyncDikidiClient  — синхронный (httpx.Client)

Пример::

    from dikidi_api import AsyncDikidiClient

    async with AsyncDikidiClient("login", "password", company_id=12345) as client:
        await client.auth()
        journal = await client.journal.get_api_data("2026-06-01", "2026-06-07")
"""
from .client import AsyncDikidiClient, SyncDikidiClient
from .exceptions import DikidiError, AuthError, ApiError

__version__ = "0.1.1"

__all__ = [
    "AsyncDikidiClient",
    "SyncDikidiClient",
    "DikidiError",
    "AuthError",
    "ApiError",
    "__version__",
]
