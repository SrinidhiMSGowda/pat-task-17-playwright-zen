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

## Setup & run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium
pytest            # add --headed to watch
```

## Rules (from the task doc)
- [ ] `.py` files with proper function names and comments
- [ ] pytest HTML report generated (`reports/report.html`)
- [ ] No real credentials committed (use `.env`)
- [ ] Pushed to GitHub, repo URL pasted in the Zen portal
