import pytest


@pytest.mark.authentication
def test_verify_login_without_email_returns_400(api):
    response = api.post("/verifyLogin", data={"password": "SomePassword123!"})

    assert response.status_code == 200
    payload = response.json()
    assert payload["responseCode"] == 400
    assert "email" in payload["message"].lower()
    
@pytest.mark.authentication
def test_verify_login(api_logger):
    response = api_logger("POST", "/verifyLogin", data={"email": " example@gmail.com", "password": " Test@123"})
    assert response.status_code == 200
    payload = response.json()
    assert payload["responseCode"] == 200
    assert "User exists!" in payload["message"]   #asserting the success message if the given message is not provided then an error is caused
    


@pytest.mark.authentication
def test_delete_verify_login_method_is_not_supported(api):
    response = api.delete("/verifyLogin")

    assert response.status_code == 200
    payload = response.json()
    assert payload["responseCode"] == 405
    assert "not supported" in payload["message"].lower()


@pytest.mark.authentication
def test_verify_login_with_invalid_credentials_returns_404(api):
    response = api.post(
        "/verifyLogin",
        data={
            "email": "pytest.invalid.user@example.com",
            "password": "DefinitelyWrongPassword123!",
        },
    )

    assert response.status_code == 200
    payload = response.json()
    assert payload["responseCode"] == 404
    assert "user not found" in payload["message"].lower()
