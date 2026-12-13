playwright_framework/
│
├── config/
│   └── environments.json
│
├── data/
│   └── login_data.json
│
├── pages/
│   └── login_page.py
│
├── tests/
│   └── test_login.py
│
├── utils/
│   └── data_loader.py
│
├── conftest.py
└── pytest.ini

Your requirements are:

Use the official pytest-playwright built-in page fixture; don't manually launch Playwright.

Add --env with pytest_addoption().
Create an env fixture.
Create an environment_config fixture.
Override browser_context_args.
Set base_url from environment configuration.
Store login test data in JSON.
Load JSON through data_loader.py.
Use @pytest.mark.parametrize().
Run the full login flow for each dataset.