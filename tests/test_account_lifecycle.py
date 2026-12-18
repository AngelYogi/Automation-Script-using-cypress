import os
import uuid

import pytest


@pytest.mark.account
def test_create_get_update_and_delete_account(api):
    # This test creates and deletes a real account on the practice website.
    # Set AE_ACCOUNT_PASSWORD to opt in. A unique email is generated per run.
    password = os.getenv("AE_ACCOUNT_PASSWORD")
    if not password:
        pytest.skip("Set AE_ACCOUNT_PASSWORD to enable account lifecycle test")

    email = f"pytest_{uuid.uuid4().hex[:12]}@example.com"
    account = {
        "name": "Pytest API User",
        "email": email,
        "password": password,
        "title": "Mr",
        "birth_date": "10",
        "birth_month": "5",
        "birth_year": "1995",
        "firstname": "Pytest",
        "lastname": "Tester",
        "company": "API QA",
        "address1": "1 Test Street",
        "address2": "Test District",
        "country": "Canada",
        "zipcode": "A1A1A1",
        "state": "Ontario",
        "city": "Toronto",
        "mobile_number": "1234567890",
    }

    created = False
    try:
        create_response = api.post("/createAccount", data=account)
        assert create_response.status_code == 200
        create_payload = create_response.json()
        assert create_payload["responseCode"] == 201
        assert "user created" in create_payload["message"].lower()
        created = True

        detail_response = api.get("/getUserDetailByEmail", params={"email": email})
        assert detail_response.status_code == 200
        detail_payload = detail_response.json()
        assert detail_payload["responseCode"] == 200
        assert detail_payload["user"]["email"] == email

        updated_account = {**account, "name": "Pytest API User Updated"}
        update_response = api.put("/updateAccount", data=updated_account)
        assert update_response.status_code == 200
        update_payload = update_response.json()
        assert update_payload["responseCode"] == 200
        assert "user updated" in update_payload["message"].lower()

    finally:
        # Cleanup even if the retrieval or update assertion fails.
        if created:
            delete_response = api.delete(
                "/deleteAccount",
                data={"email": email, "password": password},
            )
            assert delete_response.status_code == 200
            delete_payload = delete_response.json()
            assert delete_payload["responseCode"] == 200
            assert "account deleted" in delete_payload["message"].lower()
