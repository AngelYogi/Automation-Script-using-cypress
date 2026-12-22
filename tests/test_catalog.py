import pytest

#python saves the response as dictionary and then later provides it in json form 
"""
@pytest.mark.catalog
def test_get_all_products_returns_product_list(api):
    response = api.get("/productsList")

    assert response.status_code == 200
    payload = response.json()
    assert payload["responseCode"] == 200
    assert isinstance(payload["products"], list)
    assert payload["products"], "Products list should not be empty"

    first_product = payload["products"][0]
    for field in ("id", "name", "price", "brand", "category"):
        assert field in first_product 
"""


@pytest.mark.catalog
def test_get_all_products(api_logger):
    response = api_logger( "GET", "/productsList")
    
    assert response.status_code == 200
    payload = response.json()                   #Parses the JSON response body into a Python dict and assigns it to payload.
    assert payload["responseCode"] == 200
    assert isinstance(payload["products"], list)
    assert len(payload["products"]) > 0
    assert payload["products"], "products list should not be empty"
    
    first_product = payload["products"][0]
    for field in ("id", "name", "price", "brand", "category"):
        assert field in first_product 


@pytest.mark.catalog
def test_post_products_list_is_not_supported(api):
    response = api.post("/productsList", data={})

    assert response.status_code == 200
    payload = response.json()
    assert payload["responseCode"] == 405
    assert "not supported" in payload["message"].lower()
    
@pytest.mark.catalog
def test_post_to_productlist_api(api_logger):
    response = api_logger("POST", "/productsList", data={})
    assert response.status_code == 200
    payload = response.json()
    assert payload["responseCode"] == 405
    assert "not supported" in payload["message"].lower()


"""
@pytest.mark.catalog
def test_get_all_brands_returns_brand_list(api_logger):
    response = api_logger("GET", "/brandsList")

    assert response.status_code == 200
    payload = response.json()
    assert payload["responseCode"] == 200
    assert isinstance(payload["brands"], list)
    assert payload["brands"], "Brands list should not be empty"
    assert "brand" in payload["brands"][0]"""
    
@pytest.mark.catalog
def test_get_allbrand(api_logger):
    response = api_logger("GET", "/brandsList")
    
    assert response.status_code == 200
    payload = response.json()
    assert payload["responseCode"] == 200
    assert isinstance(payload["brands"], list)
    assert payload["brands"], "brands list should not be empty"
    assert "brand" in payload["brands"][0]

    

@pytest.mark.catalog
def test_put_brands_list_is_not_supported(api):
    response = api.put("/brandsList", data={})

    assert response.status_code == 200
    payload = response.json()
    assert payload["responseCode"] == 405
    assert "not supported" in payload["message"].lower()
    
@pytest.mark.catalog
def test_put_to_all_brandslist(api_logger):
    response = api_logger("PUT", "/brandsList", data={})
    assert response.status_code == 200
    payload = response.json()
    assert payload["responseCode"] == 405
    assert "not supported" in payload["message"].lower() #Lowercases payload["message"] and asserts that "not supported" appears in it, making the text check case-insensitive so minor casing changes don't cause brittle failures.
