# API Test Suite with Automated Regression (pytest)

A Python-based automated test suite for the public Restful-Booker API, designed to demonstrate manual-to-automation QA progression with functional, negative, boundary, and regression coverage.

## What This Project Demonstrates
- Structured API test case design
- Positive and negative validation logic
- Boundary and edge-case testing discipline
- Regression tagging for release-critical checks
- HTML reporting for stakeholder visibility
- GitHub Actions CI for automated regression execution

## System Under Test
- API: Restful-Booker
- Docs: https://restful-booker.herokuapp.com/apidoc/index.html
- Default base URL: `https://restful-booker.herokuapp.com`

## Tech Stack
- Python
- pytest
- requests
- pytest-html
- GitHub Actions

## Project Structure

```text
api-test-suite/
├── tests/
│   ├── test_auth.py
│   ├── test_bookings_positive.py
│   ├── test_bookings_negative.py
│   ├── test_bookings_boundary.py
│   └── test_regression.py
├── utils/
│   ├── api_client.py
│   └── test_data.py
├── reports/
│   └── latest_report.html
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .github/workflows/test_ci.yml
└── README.md
```

## Test Coverage
### Functional (Positive)
- Auth token generation
- Create booking
- Retrieve booking by id
- Update booking with token
- Partial update with token
- Delete booking with token

### Negative
- Update without token (forbidden)
- Delete with invalid token (forbidden)
- Non-existent booking retrieval
- Missing required field handling
- Malformed JSON handling

### Boundary
- Maximum-length firstname field
- Zero total price
- Invalid date range behavior (tracked as known defect-style expectation)

### Regression
Critical release checks are tagged with:
- `@pytest.mark.regression`

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run Tests

Run full suite:

```bash
pytest --html=reports/latest_report.html --self-contained-html
```

Run regression-only suite:

```bash
pytest -m regression --html=reports/latest_report.html --self-contained-html
```

Run negative-only suite:

```bash
pytest -m negative
```

## Environment Variables
Optional overrides:
- `BOOKER_BASE_URL` (default: `https://restful-booker.herokuapp.com`)
- `BOOKER_USERNAME` (default: `admin`)
- `BOOKER_PASSWORD` (default: `password123`)

Example:

```bash
export BOOKER_BASE_URL="https://restful-booker.herokuapp.com"
export BOOKER_USERNAME="admin"
export BOOKER_PASSWORD="password123"
```

## CI Pipeline
The GitHub Actions workflow:
1. installs dependencies
2. runs pytest suite
3. generates `reports/latest_report.html`
4. uploads report as a build artifact

Workflow file: `.github/workflows/test_ci.yml`

## Defect Tracking Approach
Automated regressions surface defects as failing tests. For formal tracking:
- map failing test id to issue id
- include request/response payload snapshot
- classify severity and priority

## Known Behavior Notes
- Restful-Booker accepts some semantically invalid date ranges; this is represented as a non-strict `xfail` boundary test for visibility.
- The suite includes availability guarding in `conftest.py` to skip execution if the public API is temporarily unreachable.

## Extension Ideas
1. Add schema validation (JSON Schema / Pydantic).
2. Add contract tests and response-time assertions.
3. Add Allure reporting and trend dashboards.
4. Add nightly scheduled regression workflow.
