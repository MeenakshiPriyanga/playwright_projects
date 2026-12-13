import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.data_loader import load_json


@pytest.fixture
def database():
    data = {"user": "Priya", "status": "active"}
    print("Creating db")
    yield data
    print("Disconnect DB")


def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="qa",
        help="Test environment",
    )


@pytest.fixture(scope="session")
def env(request):
    return request.config.getoption("--env")


@pytest.fixture(scope="session")
def environment_config(env):
    config = load_json("config/environments.json")
    return config["environments"][env]


@pytest.fixture(scope="session")
def base_url(environment_config):
    return environment_config["base_url"]


@pytest.fixture(scope="session")
def browser_context_args():
    return {
        "viewport": {"width": 1440, "height": 900},
        "locale": "en-US",
        "timezone_id": "Asia/Kolkata",
    }


@pytest.fixture(scope="session")
def login_data():
    return load_json("data/login_data.json")
