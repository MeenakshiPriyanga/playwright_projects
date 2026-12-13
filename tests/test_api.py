from playwright.sync_api import expect

def test_get_user(api_context):
    response = api_context.get(
        "/users/1"
    )

    assert response.status == 200
    expect(response).to_be_ok()
    
def test_get_user1(api_context):
    response = api_context.get(
        "/users/101"
    )

    assert response.status == 200

    data = response.json()

    assert data["id"] == 101

    assert data["name"] == "Priya"

    assert data["role"] == "Analyst"    