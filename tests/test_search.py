import pytest


@pytest.mark.search
@pytest.mark.parametrize("term", ["top", "tshirt", "jean"])
def test_search_product_with_valid_term_returns_results(api, term):
    response = api.post("/searchProduct", data={"search_product": term})

    assert response.status_code == 200
    payload = response.json()
    assert payload["responseCode"] == 200
    assert isinstance(payload["products"], list)
    assert payload["products"], f"Expected search results for: {term}"


@pytest.mark.search
def test_search_product_without_required_parameter_returns_400(api):
    response = api.post("/searchProduct", data={})

    assert response.status_code == 200
    payload = response.json()
    assert payload["responseCode"] == 400
    assert "search_product" in payload["message"].lower()
