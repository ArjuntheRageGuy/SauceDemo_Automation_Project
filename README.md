# SauceDemo Selenium Automation Project

Automated Pytest + Selenium testing project for the SauceDemo Swag Labs application.

## Technology

- Python 3
- Selenium WebDriver
- Pytest
- pytest-html
- pytest-xdist
- Page Object Model

## Setup

```powershell
cd "C:\Users\User\PycharmProjects\SauceDemo Auto-Testing"
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Google Chrome must be installed.

## Execution

Run the complete suite:

```powershell
pytest
```

Run one module:

```powershell
pytest tests/test_login.py
```

Generate an HTML report:

```powershell
pytest --html=reports/test_report.html --self-contained-html
```

Run tests in parallel:

```powershell
pytest -n auto
```

Run headlessly:

```powershell
$env:SAUCEDEMO_HEADLESS="1"
pytest
```

## Project Structure

- `config/`: application and credential configuration
- `pages/`: Page Object Model classes
- `tests/`: grouped automated test cases
- `conftest.py`: browser fixture and screenshot hook
- `screenshots/`: screenshots produced for failed tests
- `reports/`: HTML execution reports
- `docs/`: test documentation
