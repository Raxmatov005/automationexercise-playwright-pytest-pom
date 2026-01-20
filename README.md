# AutomationExercise E2E (Pytest + Playwright + POM + Allure)

This project automates the following flow on https://www.automationexercise.com/:
1) Registration
2) Add 2 products to Cart
3) Check added products in Cart
4) Buy all products in the Cart
5) Generate Allure report

## Prerequisites
- Python 3.10+
- (Recommended) virtualenv

## Setup
```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
python -m playwright install
```

## Run tests
```bash
pytest -q
```

## Run with Allure
```bash
pytest -q --alluredir=allure-results
allure serve allure-results
```

## Environment variables (optional)
- `HEADLESS` (default: 1) -> set `0` to see browser
- `SLOW_MO_MS` (default: 0) -> e.g. 200 for slower actions
- `BASE_URL` (default: https://www.automationexercise.com)

Example:
```bash
set HEADLESS=0
set SLOW_MO_MS=200
pytest -q --alluredir=allure-results
```
