# Automation Exercise - Python REST API Test Suite

Pytest + Requests framework for the public API practice scenarios documented at:
https://automationexercise.com/api_list

## 1. Requirements

- Python 3.11 or newer
- pip
- Internet connection

## 2. Create and activate a virtual environment

macOS / Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Windows PowerShell:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

## 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## 4. Run tests

Run the complete suite:

```bash
pytest
```

Run only catalogue tests:

```bash
pytest -m catalog
```

Run only search tests:

```bash
pytest -m search
```

Run only authentication tests:

```bash
pytest -m authentication
```

Generate an HTML report:

```bash
pytest --html=reports/api-report.html --self-contained-html
```

Create the `reports` directory first if it does not exist:

```bash
mkdir -p reports
```

## 5. Optional account lifecycle test

The account test creates a real disposable account, retrieves it, updates it,
and deletes it. It is skipped by default.

macOS / Linux:

```bash
AE_ACCOUNT_PASSWORD='Use-A-Unique-Test-Password-123!' pytest -m account
```

PowerShell:

```powershell
$env:AE_ACCOUNT_PASSWORD='Use-A-Unique-Test-Password-123!'
pytest -m account
```

A unique email is generated for each run. Do not use a password you use elsewhere.
The test attempts account deletion in a `finally` block after successful creation.

## 6. Important testing design note

The public API documentation describes application-level outcomes such as 400,
404, and 405. The service commonly returns these in the JSON `responseCode`
field while the actual HTTP transport status is 200. The tests therefore assert
both layers separately:

- `response.status_code`: actual HTTP status
- `response.json()["responseCode"]`: API's documented outcome

If the live service changes its transport behavior, inspect the raw response and
update the transport-status assertion while preserving the business-code check.

## 7. Framework structure

```text
automationexercise-python-api/
├── src/
│   ├── __init__.py
│   └── api_client.py
├── tests/
│   ├── test_catalog.py
│   ├── test_search.py
│   ├── test_authentication.py
│   └── test_account_lifecycle.py
├── conftest.py
├── pytest.ini
├── requirements.txt
└── README.md
```
