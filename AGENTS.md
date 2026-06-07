---
# dikidi-api — Unofficial Dikidi API Client

## About

**dikidi-api** — Python library for the Dikidi beauty salon booking platform.
Based on reverse-engineered real browser AJAX requests.
Built on `httpx` — both async and sync.

**Author:** Aleksandr Bevz (as-bivz@yandex.ru)
**License:** MIT
**Repository:** https://github.com/asbevz/dikidi-api
**PyPI:** https://pypi.org/project/dikidi-api/

---

## Project Structure

```
dikidi-api/
├── dikidi_api/
│   ├── __init__.py           # Exports: AsyncDikidiClient, SyncDikidiClient, exceptions
│   ├── client.py             # Both clients (httpx.AsyncClient + httpx.Client)
│   ├── _endpoint.py          # BaseEndpoint, AsyncBaseEndpoint, SyncBaseEndpoint
│   ├── _sniff_api.py         # Playwright sniffer for endpoint discovery
│   ├── exceptions.py         # DikidiError, AuthError, ApiError
│   ├── endpoints/
│   │   ├── __init__.py
│   │   ├── journal.py, clients.py, schedule.py, services.py
│   │   ├── finance.py, marketing.py, company.py
│   │   └── (each has Async* and Sync* class pairs)
│   └── tests/
│       ├── test_unit.py        # 14 unit tests (mocked HTTP)
│       └── test_integration.py # 14 integration tests (live API)
├── .github/
│   ├── workflows/
│   │   ├── ci.yml            # CI: test matrix 3.11–3.14
│   │   └── release.yml       # CD: publish to PyPI on tag
│   └── dependabot.yml        # Weekly dependency updates
├── pyproject.toml            # hatchling + uv, httpx dependency
├── CHANGELOG.md
├── README.md
├── LICENSE
├── .gitignore
├── AGENTS.md
└── QWEN.md
```

---

## Tech Stack

| Component | Technology |
|---|---|
| Language | Python 3.11+ |
| HTTP Client | `httpx` (AsyncClient + Client) |
| Validation | native types |
| Build | `hatchling` / `uv` |
| Tests | `pytest` + `pytest-asyncio` |

### Dependencies

- `httpx >= 0.28`

### Dev Dependencies

- `pytest >= 8`
- `pytest-asyncio >= 0.24`
- `python-dotenv >= 1.0`

---

## Architecture

### Two Clients, Shared Endpoints

| Class | HTTP Client | Methods |
|---|---|---|
| `AsyncDikidiClient` | `httpx.AsyncClient` | `async` |
| `SyncDikidiClient` | `httpx.Client` | sync |

Both clients have identical public surface — same endpoint groups, same method names.
Async methods are `await`-ed, sync methods are not.

### BaseEndpoint Hierarchy

```
BaseEndpoint          — company_id property
├── AsyncBaseEndpoint — async _get / _post
└── SyncBaseEndpoint  — sync _get / _post
```

Each endpoint module defines two classes (e.g. `AsyncJournalEndpoint` + `SyncJournalEndpoint`).
Payload-building logic is shared via module-level functions.

### Auth Flow

1. POST `number` + `password` → `auth.dikidi.ru/ajax/user/auth/`
2. GET `/en/owner/journal/?company={id}` — establishes session context
3. All subsequent requests through the same httpx client

### Response Formats

Most GET endpoints return HTML fragments for page rendering:
```json
{"container": ".main-pane", "html": "...", "title": "..."}
```

Structured data endpoints:
- `journal.get_api_data()` → `{"masters": {...}, "resources": {...}}`
- `clients.find()` → `[{"id": "...", "name": "...", "phone": "..."}]`
- `journal.get_finance_widget_data()` → `{"items": [...], "total": 0}`

### Exception Hierarchy

- `DikidiError(Exception)` — base
  - `AuthError` — authentication failure
  - `ApiError` — HTTP errors with `status_code` and `response_body`

---

## Endpoint Inventory

All endpoints on `dikidi.ru` unless noted. Source: `_sniff_api.py` + `sniffed_requests.json`

| Group | Endpoint | Method | Response |
|-------|----------|--------|----------|
| journal | `/en/owner/ajax/journal/api/` | POST | Structured |
| journal | `/en/owner/ajax/journal/page/` | GET | HTML |
| journal | `/owner/ajax/journal/appointment_list/` | GET | JSON |
| journal | `/owner/ajax/journal/filters_data/` | GET | JSON |
| journal | `/en/owner/ajax/journal/finance_widget_data/` | GET | JSON |
| journal | `/en/owner/ajax/journal/get_appointment_config/` | GET | JSON |
| clients | `/en/owner/ajax/clients/filter/` | GET | HTML |
| clients | `/en/owner/ajax/clients/find/` | POST | JSON |
| clients | `/en/owner/ajax/clients/dataOnLoad/` | POST | JSON |
| schedule | `/en/owner/ajax/schedule/page/` | GET | HTML |
| services | `/en/owner/ajax/services/filter/` | GET | HTML |
| services | `/en/owner/ajax/masters/filter/` | GET | HTML |
| finance | 6 endpoints: bonuses, payment, payroll, settlements, sheets, schemes | GET | HTML |
| marketing | 9 endpoints: mailing, reviews, retention, seasonTickets, certificates, tips, fines, ats, sms | GET | HTML |
| company | 8 endpoints: profile, permissions, notifications, alerts, chat, chat/unread, onlineRecord, resources | GET | HTML/JSON |

---

## Development Commands

```bash
uv sync                      # Install all deps
uv run pytest -v             # Run 14 unit tests (no API calls)
uv run pytest -m integration # Run 14 integration tests (live API)
uv build                     # Build sdist + wheel
uv publish                   # Publish to PyPI
```
