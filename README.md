# Playwright QA Suite

## Problem
Manual regression checks are slow and easy to miss. This suite automates key user journeys and API checks so changes can be verified consistently.

## Tech stack
Python · Playwright · pytest

## Features
- UI tests for critical user flows
- API tests for status codes and response data
- Reusable fixtures and page-object style helpers
- Clear assertions and readable test names
- Screenshots and traces available on failure through Playwright tooling

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
playwright install
pytest
```

## Tests
26/26 tests passing.

## What I learned
- Writing stable locators and avoiding flaky waits
- Combining UI and API coverage in one suite
- Structuring fixtures for reusable setup
- Debugging failures with traces and screenshots
