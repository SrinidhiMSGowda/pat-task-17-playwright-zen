# Task 17: Playwright login/logout on the Zen portal
Doc: https://docs.google.com/document/d/10zftp4dZkO-ZvSa5ER0PMhO2zxR78rxbse-YEvxjK60/edit

Same flow and checks as **Task 14**, but written with **Python Playwright + pytest**.
Requirements: POM, explicit waits, OOP and exception handling.
Tests:
- Successful login
- Failed login
- The username and password fields
- The submit button
- The logout button

Output: a pytest HTML report. Remove your credentials before you push.

## Project structure
```
.env.example
.gitignore
config.py
main.py
pages/base_page.py
pages/dashboard_page.py
pages/login_page.py
pytest.ini
requirements.txt
tests/test_task17.py
tests/test_zen_login.py
```

## Setup & run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # if the project uses credentials - fill it in
playwright install chromium
python main.py
pytest                             # add --headed to watch; reports/report.html
```

## Notes
- Put your Zen login in `.env` (`ZEN_USERNAME`, `ZEN_PASSWORD`). Tests that need it are skipped when it is missing.
