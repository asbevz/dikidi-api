"""
Запускает браузер, логинится и перехватывает API-запросы Dikidi.

Используется для обратного инжиниринга — обновления списка endpoint'ов
при изменении фронтенда Dikidi.

Использование::

    uv run python -m dikidi_api._sniff_api
"""
from __future__ import annotations

import json
from pathlib import Path

from dotenv import dotenv_values
from playwright.sync_api import sync_playwright
import requests as req

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT = PROJECT_ROOT / "sniffed_requests.json"
API_HOST = "https://dikidi.ru"
AUTH_HOST = "https://auth.dikidi.ru"


def main() -> None:
    env = dotenv_values(PROJECT_ROOT / ".env")
    login = env.get("LOGIN_DIKIDI")
    password = env.get("PASSWORD_DIKIDI")
    company_id = env.get("COMPANY_DIKIDI")

    if not login or not password or not company_id:
        print("Заполните LOGIN_DIKIDI, PASSWORD_DIKIDI, COMPANY_DIKIDI в .env")
        return

    HEADERS = {
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    }

    # 1. Авторизация
    s = req.Session()
    print("Авторизация...")
    resp = s.post(
        f"{AUTH_HOST}/ajax/user/auth/",
        data={"number": login, "password": password},
        headers=HEADERS,
    )
    auth_data = resp.json()
    if "callback" not in auth_data or "sw.auth.complete" not in str(auth_data["callback"]):
        print("Ошибка авторизации:", auth_data)
        return
    print("Успешно авторизован")

    # 2. Визит на страницу журнала
    print("Устанавливаю контекст сессии...")
    s.get(f"{API_HOST}/en/owner/journal/?company={company_id}", headers=HEADERS)

    cookies = [
        {
            "name": c.name,
            "value": c.value,
            "domain": c.domain.lstrip(".") if c.domain else ".dikidi.ru",
            "path": c.path or "/",
        }
        for c in s.cookies
    ]

    captured: list[dict[str, object]] = []
    visited_urls: set[str] = set()

    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            args=["--disable-blink-features=AutomationControlled"],
        )
        context = browser.new_context(
            user_agent=(
                "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                "AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36"
            ),
            viewport={"width": 1280, "height": 900},
            locale="en-US",
        )
        context.add_cookies(cookies)
        page = context.new_page()

        def on_request(request):
            url = request.url
            if "dikidi.ru" not in url:
                return
            if request.resource_type in ("image", "font", "stylesheet", "media"):
                return
            if url in visited_urls:
                return
            visited_urls.add(url)

            entry: dict[str, object] = {
                "method": request.method,
                "url": url,
                "resource_type": request.resource_type,
            }
            if request.method == "POST":
                try:
                    post_data = request.post_data
                    if post_data and len(post_data) > 10:
                        entry["post_data"] = post_data
                except Exception:
                    pass
            captured.append(entry)
            print(f"  [{request.method}] {url.replace('https://dikidi.ru', '')[:100]}")

        page.on("request", on_request)

        print(f"\nОткрываю owner/journal (company={company_id})...")
        page.goto(
            f"{API_HOST}/en/owner/journal/?company={company_id}",
            wait_until="networkidle",
        )
        print("✅ Страница загружена")

        print("\n" + "=" * 60)
        print("  ТЕПЕРЬ ПОНАЖИМАЙТЕ РАЗДЕЛЫ В БРАУЗЕРЕ")
        print("  (Журнал, Клиенты, Расписание, Финансы, Отзывы...)")
        print("  Браузер закроется сам через 120 секунд.")
        print("=" * 60)

        page.wait_for_timeout(120_000)

        print(f"\nПерехвачено запросов: {len(captured)}")
        OUTPUT.write_text(
            json.dumps(captured, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        print(f"Сохранено в {OUTPUT}")

        try:
            browser.close()
        except Exception:
            pass


if __name__ == "__main__":
    main()
