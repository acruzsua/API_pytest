# Restful Booker API Test Automation Framework

Portfolio-quality API test automation framework for the public [Restful Booker](https://restful-booker.herokuapp.com) API. It uses Python, pytest, requests, Pydantic DTOs, reusable builders, domain clients, and reporting integrations suitable for SDET interviews and real team starter projects.

## Architecture

The framework keeps tests short and business-oriented:

- `clients/`: domain API clients. Tests never call `requests` directly.
- `models/`: Pydantic DTOs for request and response contracts.
- `builders/`: fluent test data builders that return DTOs.
- `assertions/`: reusable assertion helpers.
- `config/`: centralized settings loaded from environment variables or `.env`.
- `flows/`: optional readable API workflows for multi-step lifecycle tests.
- `schemas/`: JSON Schema files used for contract checks.
- `tests/`: pytest tests grouped by API behavior.

## Design Patterns Used

- **API Client Pattern**: `BaseClient` owns base URL handling, default headers, auth headers, request execution, logging, timeout handling, JSON serialization, and shared HTTP verbs. `AuthClient`, `BookingClient`, and `PingClient` expose only domain-specific methods.
- **Builder Pattern**: `AuthBuilder` and `BookingBuilder` create valid and invalid payloads without raw JSON in tests.
- **DTO / Model Pattern**: Pydantic models represent API payloads such as `Booking`, `BookingDates`, `AuthRequest`, `AuthResponse`, and `CreateBookingResponse`.
- **Assertion Helper Pattern**: helpers such as `assert_status_code`, `assert_booking_matches`, and `assert_token_present` keep tests focused.
- **Configuration Object Pattern**: `Settings` centralizes `BASE_URL`, `API_TIMEOUT`, `ADMIN_USERNAME`, `ADMIN_PASSWORD`, `ENVIRONMENT`, and `REPORT_PATH`.
- **Factory / Fixture Pattern**: pytest fixtures provide clients, settings, auth token, and default booking data.
- **Facade / Flow Pattern**: `BookingFlow` keeps longer lifecycle tests readable where it helps.

## Installation

```bash
cd api-framework
python -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install .
```

On macOS/Linux, activate with:

```bash
source .venv/bin/activate
```

## Configuration

Copy the example environment file:

```bash
cp .env.example .env
```

Default values:

```env
BASE_URL=https://restful-booker.herokuapp.com
API_TIMEOUT=10
ADMIN_USERNAME=admin
ADMIN_PASSWORD=password123
ENVIRONMENT=local
REPORT_PATH=reports
```

Environment variables override `.env` values.

## Running Tests

Run the full suite:

```bash
pytest
```

Run smoke tests:

```bash
pytest -m smoke
```

Run negative tests:

```bash
pytest -m negative
```

Run booking CRUD tests:

```bash
pytest -m crud
```

Run tests in parallel:

```bash
pytest -n auto
```

Run with retries for transient API/network failures:

```bash
pytest --reruns 2 --reruns-delay 1
```

## Reports

`pytest.ini` writes reports under `reports/` by default:

- pytest-html: `reports/pytest-html/report.html`
- Allure results: `reports/allure-results`

Generate an Allure HTML report if the Allure CLI is installed:

```bash
allure serve reports/allure-results
```

## How Clients Serialize DTOs

Builders return Pydantic models:

```python
booking = BookingBuilder.default_booking().with_firstname("Antonio").build()
response = booking_client.create_booking(booking)
```

`BaseClient` checks whether the payload is a Pydantic `BaseModel` and serializes it with:

```python
payload.model_dump(mode="json", exclude_none=True)
```

This keeps dates JSON-ready and removes empty optional fields from PATCH payloads.

## Example Test

```python
def test_create_booking(booking_client, default_booking):
    response = booking_client.create_booking(default_booking)

    assert_status_code(response, 200)
    create_response = CreateBookingResponse.model_validate(response.json())
    assert create_response.bookingid is not None
    assert_booking_matches(create_response.booking, default_booking)
```

## CI/CD

GitHub Actions workflow:

- `.github/workflows/api-tests.yml`
- runs on push and pull request
- installs Python 3.11
- installs dependencies
- runs `ruff check .`
- runs `pytest`
- uploads reports as artifacts

Optional Azure DevOps pipeline:

- `.pipelines/azure.api.tests.yml`
- installs Python 3.11
- runs lint and tests
- publishes JUnit results and reports

## Notes

Restful Booker is a public demo API, so occasional latency or transient server behavior can happen. The framework includes timeout handling, optional reruns, concise logging, and report attachments to make failures diagnosable without leaking auth tokens.

