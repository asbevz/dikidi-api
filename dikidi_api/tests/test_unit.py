"""Unit-тесты dikidi-api на httpx (мокированный HTTP)."""
from __future__ import annotations

from unittest.mock import AsyncMock, MagicMock, patch

import httpx
import pytest

from dikidi_api import AsyncDikidiClient, SyncDikidiClient
from dikidi_api.exceptions import ApiError, AuthError

# ── Helpers ───────────────────────────────────────────────────

AUTH_OK = {"callback": [["sw.auth.complete", {"time": 0}]]}
EMPTY_HTML = {"container": ".main-pane", "html": "<div></div>"}


def _mock_httpx_response(status: int = 200, json_data: object = None) -> MagicMock:
    resp = MagicMock(spec=httpx.Response)
    resp.status_code = status
    resp.json.return_value = json_data
    resp.text = str(json_data) if json_data else ""
    resp.url = httpx.URL("https://dikidi.ru/test")
    return resp


# ── Async client tests ───────────────────────────────────────


class TestAsyncAuth:
    @pytest.mark.asyncio
    async def test_success(self):
        client = AsyncDikidiClient("l", "p", 12345)
        with patch.object(client._client, "post") as mock_post, \
             patch.object(client._client, "get") as mock_get:
            mock_post.return_value = _mock_httpx_response(json_data=AUTH_OK)
            mock_get.return_value = _mock_httpx_response()
            await client.auth()
            assert client._auth_ok is True
        await client.close()

    @pytest.mark.asyncio
    async def test_failure_raises(self):
        client = AsyncDikidiClient("l", "p", 12345)
        with patch.object(client._client, "post") as mock_post:
            mock_post.return_value = _mock_httpx_response(
                json_data={"callback": [["sw.auth.error", {}]]},
            )
            with pytest.raises(AuthError):
                await client.auth()
        await client.close()


class TestAsyncGet:
    @pytest.mark.asyncio
    async def test_basic(self):
        client = AsyncDikidiClient("l", "p", 12345)
        with patch.object(client._client, "request") as mock_req:
            mock_req.return_value = _mock_httpx_response(json_data=EMPTY_HTML)
            result = await client.get("/path")
            assert result == EMPTY_HTML
        await client.close()

    @pytest.mark.asyncio
    async def test_raises_on_400(self):
        client = AsyncDikidiClient("l", "p", 12345)
        with patch.object(client._client, "request") as mock_req:
            mock_req.return_value = _mock_httpx_response(status=400, json_data=None)
            with pytest.raises(ApiError):
                await client.get("/path")
        await client.close()


class TestAsyncPost:
    @pytest.mark.asyncio
    async def test_basic(self):
        client = AsyncDikidiClient("l", "p", 12345)
        with patch.object(client._client, "request") as mock_req:
            mock_req.return_value = _mock_httpx_response(json_data={"ok": True})
            result = await client.post("/path", data="foo=bar")
            assert result == {"ok": True}
        await client.close()

    @pytest.mark.asyncio
    async def test_referer_header(self):
        client = AsyncDikidiClient("l", "p", 777)
        with patch.object(client._client, "request") as mock_req:
            mock_req.return_value = _mock_httpx_response(json_data={})
            await client.post("/path")
            _, kwargs = mock_req.call_args
            assert "777" in kwargs.get("headers", {}).get("referer", "")
        await client.close()

    @pytest.mark.asyncio
    async def test_content_type_for_string_data(self):
        client = AsyncDikidiClient("l", "p", 1)
        with patch.object(client._client, "request") as mock_req:
            mock_req.return_value = _mock_httpx_response(json_data={})
            await client.post("/path", data="a=b")
            _, kwargs = mock_req.call_args
            ct = kwargs.get("headers", {}).get("content-type", "")
            assert "form-urlencoded" in ct
        await client.close()


# ── Sync client tests ────────────────────────────────────────


class TestSyncAuth:
    def test_success(self):
        client = SyncDikidiClient("l", "p", 12345)
        with patch.object(client._client, "post") as mock_post, \
             patch.object(client._client, "get") as mock_get:
            mock_post.return_value = _mock_httpx_response(json_data=AUTH_OK)
            mock_get.return_value = _mock_httpx_response()
            client.auth()
            assert client._auth_ok is True
        client.close()

    def test_failure_raises(self):
        client = SyncDikidiClient("l", "p", 12345)
        with patch.object(client._client, "post") as mock_post:
            mock_post.return_value = _mock_httpx_response(
                json_data={"callback": [["sw.auth.error", {}]]},
            )
            with pytest.raises(AuthError):
                client.auth()
        client.close()


class TestSyncGet:
    def test_basic(self):
        client = SyncDikidiClient("l", "p", 12345)
        with patch.object(client._client, "request") as mock_req:
            mock_req.return_value = _mock_httpx_response(json_data=EMPTY_HTML)
            result = client.get("/path")
            assert result == EMPTY_HTML
        client.close()


class TestSyncPost:
    def test_basic(self):
        client = SyncDikidiClient("l", "p", 12345)
        with patch.object(client._client, "request") as mock_req:
            mock_req.return_value = _mock_httpx_response(json_data={"ok": True})
            result = client.post("/path", data="foo=bar")
            assert result == {"ok": True}
        client.close()


# ── Lifecycle ─────────────────────────────────────────────────


class TestLifecycle:
    def test_sync_context_manager(self):
        with SyncDikidiClient("l", "p", 999) as client:
            assert client.company_id == 999

    @pytest.mark.asyncio
    async def test_async_context_manager(self):
        async with AsyncDikidiClient("l", "p", 777) as client:
            assert client.company_id == 777

    def test_endpoint_structure(self):
        with SyncDikidiClient("l", "p", 1) as client:
            for attr in ("journal", "clients", "schedule", "services",
                         "finance", "marketing", "company"):
                assert hasattr(client, attr), f"Missing {attr}"
            assert not hasattr(client, "misc"), "misc should be renamed to company"
