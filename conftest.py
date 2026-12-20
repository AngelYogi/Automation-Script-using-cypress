import os
import pytest
import json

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

@pytest.fixture
def api_logger(api):
    def execute(method, endpoint, **kwargs):

        print("\n" + "=" * 70)
        print(f"REQUEST: {method} {endpoint}")
        print("=" * 70)

        if kwargs.get("params"):
            print("Query Parameters:")
            print(json.dumps(kwargs["params"], indent=4))

        if kwargs.get("data"):
            print("Request Body:")
            print(json.dumps(kwargs["data"], indent=4))

        response = api.request(
            method,
            endpoint,
            **kwargs
        )

        print("\n" + "-" * 70)
        print(f"HTTP STATUS: {response.status_code}")
        print("-" * 70)

        print("\nRESPONSE HEADERS:")
        print(dict(response.headers))

        print("\nRESPONSE BODY:")

        try:
            print(
                json.dumps(
                    response.json(),
                    indent=4,
                    ensure_ascii=False
                )
            )
        except ValueError:
            print(response.text)

        print("=" * 70 + "\n")

        return response

    return execute
