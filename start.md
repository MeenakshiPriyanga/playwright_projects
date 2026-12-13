# Project Start Notes

## Python Environment
- Virtual environment created: `.venv`
- Python version verified: `3.13.5`
- Activation command: `source .venv/bin/activate`

## Setup Summary
- Repository folder: `playwright_projects`
- Environment created successfully and activated for the current terminal session.

## Package Installation
- Install a package in the active environment: `pip install <package-name>`
- Example: `pip install requests`
- Playwright example: `pip install playwright`

<!-- The commands used were: -->

<!-- Create the environment: -->

/usr/local/bin/python3 -m venv .venv
<!-- Activate it: -->

source .venv/bin/activate

<!-- Verify Python version: -->

python --version


## Script Run

source .venv/bin/activate && python /Users/meenakshipriyanga/Documents/Code_Practice/Playwright/playwright_projects/learn/phase1.py

## Code gen

## playwright codegen --target=python-pytest https://example.com

source playwright_projects/.venv/bin/activate && playwright codegen --target=python-pytest https://example.com

## Run the Script

cd /Users/meenakshipriyanga/Documents/Code_Practice/Playwright/playwright_projects
source .venv/bin/activate
python -m pytest -q tests/login_tests.py


==========================================================

PLAYWRIGHT_HEADLESS=false python -m pytest -q tests/login_tests.py

==========================================================
python -m pytest test_add.py -v

python -m pytest db.py -v

==========================================================
mkdir -p reports && /Users/meenakshipriyanga/Documents/Code_Practice/Playwright/playwright_projects/.venv/bin/python -m pytest phase10_prac.py -v --headed --tracing=retain-on-failure --video=retain-on-failure --html=reports/report.html


==========================================================

/Users/meenakshipriyanga/Documents/Code_Practice/Playwright/playwright_projects/.venv/bin/python -m pytest phase10_prac.py -v -s

==========================================================