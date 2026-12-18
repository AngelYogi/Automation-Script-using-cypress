import os
import pytest

from src.api_client import AutomationExerciseAPI


@pytest.fixture(scope="session")
def base_url():
    return os.getenv("AE_BASE_URL", "https://automationexercise.com/api")


@pytest.fixture(scope="session")
def api(base_url):
    client = AutomationExerciseAPI(
        base_url=base_url,
        timeout=int(os.getenv("AE_TIMEOUT", "20")),
    )
    yield client
    client.close()
