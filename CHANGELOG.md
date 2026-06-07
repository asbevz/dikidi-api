# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.0] — 2026-06-07

### Added

- Async client `AsyncDikidiClient` using `httpx.AsyncClient`
- Sync client `SyncDikidiClient` using `httpx.Client`
- Paired endpoint classes: `Async*Endpoint` + `Sync*Endpoint` for all 7 groups
- 14 unit tests with mocked HTTP (no dependency on live API)
- 14 integration tests (live API, pytest.mark.integration)
- `AsyncBaseEndpoint` / `SyncBaseEndpoint` base classes
- `BaseEndpoint` with shared `company_id` property

### Changed

- **Switched from `requests` to `httpx`** — removed `requests` dependency
- **Renamed `MiscEndpoint` → `CompanyEndpoint`**, `misc` → `company` attribute
- **Renamed `_base.py` → `_endpoint.py`** — internal base class
- Moved all utility code into `dikidi_api/` package:
  - `sniff_api.py` → `dikidi_api/_sniff_api.py`
  - `test_dikidi.py` → `dikidi_api/tests/test_integration.py`
- Tests skipped automatically when `.env` is missing
- CI now runs unit tests by default, integration with `-m integration`
- `pyproject.toml`: added `httpx`, `pytest-asyncio`, `asyncio_mode = "auto"`

### Fixed

- Circular import between `client.py` and `company.py` (`CHAT_HOST` moved to `company.py`)
- Encapsulation: no endpoint accesses `_session`, `_headers()` or `_raise_on_error()` directly
- httpx `DeprecationWarning` for string POST data (`data=` → `content=`)
