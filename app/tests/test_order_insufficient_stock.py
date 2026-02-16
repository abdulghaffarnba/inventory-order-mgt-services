def test_create_order_insufficient_stock(client):
    response = client.post("/orders", json={
        "items": [
            {"product_id": 1, "quantity": 999}
        ]
    })

    assert response.status_code == 400
