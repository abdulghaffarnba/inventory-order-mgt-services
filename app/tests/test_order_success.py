def test_create_order_success(client):
    response = client.post("/orders", json={
        "items": [
            {"product_id": 1, "quantity": 2}
        ]
    })

    assert response.status_code == 201
