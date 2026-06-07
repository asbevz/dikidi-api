"""Интеграционные тесты dikidi-api (против реального API Dikidi).

Запуск:
    pytest -v -m integration
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest
from dotenv import dotenv_values

from dikidi_api import AsyncDikidiClient, SyncDikidiClient
from dikidi_api.exceptions import AuthError

_PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
_env = dotenv_values(_PROJECT_ROOT / ".env")
_has_env = all(_env.get(k) for k in ("LOGIN_DIKIDI", "PASSWORD_DIKIDI", "COMPANY_DIKIDI"))
if not _has_env:
    pytest.skip("Requires .env with LOGIN_DIKIDI, PASSWORD_DIKIDI, COMPANY_DIKIDI",
                allow_module_level=True)


# ── Fixtures ──────────────────────────────────────────────────


@pytest.fixture
def sync_client():
    with SyncDikidiClient(
        _env["LOGIN_DIKIDI"], _env["PASSWORD_DIKIDI"], _env["COMPANY_DIKIDI"],
    ) as c:
        c.auth()
        yield c


@pytest.fixture
async def async_client():
    async with AsyncDikidiClient(
        _env["LOGIN_DIKIDI"], _env["PASSWORD_DIKIDI"], _env["COMPANY_DIKIDI"],
    ) as c:
        await c.auth()
        yield c


# ── Sync tests ───────────────────────────────────────────────


class TestSync:
    @pytest.mark.integration
    def test_journal_api(self, sync_client):
        import datetime
        today = datetime.date.today().strftime("%Y-%m-%d")
        data = sync_client.journal.get_api_data(today, today)
        assert any(s in data for s in ("masters", "resources"))

    @pytest.mark.integration
    def test_finance_widget(self, sync_client):
        fw = sync_client.journal.get_finance_widget_data()
        assert "items" in fw

    @pytest.mark.integration
    def test_client_search(self, sync_client):
        result = sync_client.clients.find("Бевз")
        assert isinstance(result, list) and len(result) >= 1

    @pytest.mark.integration
    def test_services_page(self, sync_client):
        svc = sync_client.services.get_filter()
        assert "html" in svc

    @pytest.mark.integration
    def test_masters_page(self, sync_client):
        m = sync_client.services.get_masters()
        assert "html" in m

    @pytest.mark.integration
    def test_schedule_page(self, sync_client):
        s = sync_client.schedule.get_page()
        assert "html" in s

    @pytest.mark.integration
    def test_profile(self, sync_client):
        profile = sync_client.company.get_profile()
        html = profile.get("html", "")
        assert re.search(r"<h2>(.*?)</h2>", html), "h2 not found"

    @pytest.mark.integration
    def test_marketing(self, sync_client):
        for fn in (sync_client.marketing.get_mailing,
                   sync_client.marketing.get_reviews,
                   sync_client.marketing.get_season_tickets):
            assert isinstance(fn(), dict)

    @pytest.mark.integration
    def test_auth_failure(self):
        with pytest.raises(AuthError):
            c = SyncDikidiClient("wrong", "wrong", 12345)
            c.auth()

    @pytest.mark.integration
    def test_appointments(self, sync_client):
        import datetime
        today = datetime.date.today().strftime("%Y-%m-%d")
        apps = sync_client.journal.get_appointments(start=today, end=today)
        assert isinstance(apps, dict)


# ── Async tests ──────────────────────────────────────────────


class TestAsync:
    @pytest.mark.integration
    @pytest.mark.asyncio
    async def test_journal_api(self, async_client):
        import datetime
        today = datetime.date.today().strftime("%Y-%m-%d")
        data = await async_client.journal.get_api_data(today, today)
        assert any(s in data for s in ("masters", "resources"))

    @pytest.mark.integration
    @pytest.mark.asyncio
    async def test_client_search(self, async_client):
        result = await async_client.clients.find("Бевз")
        assert isinstance(result, list) and len(result) >= 1

    @pytest.mark.integration
    @pytest.mark.asyncio
    async def test_profile(self, async_client):
        profile = await async_client.company.get_profile()
        html = profile.get("html", "")
        assert re.search(r"<h2>(.*?)</h2>", html), "h2 not found"

    @pytest.mark.integration
    @pytest.mark.asyncio
    async def test_auth_failure(self):
        with pytest.raises(AuthError):
            c = AsyncDikidiClient("wrong", "wrong", 12345)
            await c.auth()
