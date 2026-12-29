from src.app import create_app


def test_create_order_api():
    app = create_app()
    client = app.test_client()

    response = client.post(
        "/orders",
        json={
            "customer_name": "Alice",
            "items": ["Laptop"],
        },
    )

    assert response.status_code == 201

    data = response.get_json()

    assert data["customer_name"] == "Alice"
    assert data["items"] == ["Laptop"]
    assert data["status"] == "Pending"
    assert "id" in data



def test_get_order_api():
    app = create_app()
    client = app.test_client()

    create_response = client.post(
        "/orders",
        json={
            "customer_name": "Alice",
            "items": ["Laptop"],
        },
    )

    assert create_response.status_code == 201

    created_order = create_response.get_json()
    order_id = created_order["id"]

    response = client.get(f"/orders/{order_id}")

    assert response.status_code == 200

    retrieved_order = response.get_json()

    assert retrieved_order == created_order


def test_get_order_api_returns_404_for_unknown_id():
    app = create_app()
    client = app.test_client()

    response = client.get("/orders/nonexistent-id")

    assert response.status_code == 404

    data = response.get_json()

    assert data["error"] == "Order not found"


def test_update_order_status_api():
    app = create_app()
    client = app.test_client()

    create_response = client.post(
        "/orders",
        json={
            "customer_name": "Alice",
            "items": ["Laptop"],
        },
    )

    assert create_response.status_code == 201

    order_id = create_response.get_json()["id"]

    response = client.patch(
        f"/orders/{order_id}/status",
        json={"status": "Processing"},
    )

    assert response.status_code == 200

    updated_order = response.get_json()

    assert updated_order["id"] == order_id
    assert updated_order["status"] == "Processing"

    get_response = client.get(f"/orders/{order_id}")

    assert get_response.status_code == 200
    assert get_response.get_json()["status"] == "Processing"


def test_update_order_status_api_rejects_invalid_status():
    app = create_app()
    client = app.test_client()

    create_response = client.post(
        "/orders",
        json={
            "customer_name": "Alice",
            "items": ["Laptop"],
        },
    )

    order_id = create_response.get_json()["id"]

    response = client.patch(
        f"/orders/{order_id}/status",
        json={"status": "Unknown"},
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == "Invalid order status"

    get_response = client.get(f"/orders/{order_id}")

    assert get_response.get_json()["status"] == "Pending"


def test_update_order_status_api_returns_404_for_unknown_order():
    app = create_app()
    client = app.test_client()

    response = client.patch(
        "/orders/nonexistent-id/status",
        json={"status": "Processing"},
    )

    assert response.status_code == 404
    assert response.get_json()["error"] == "Order not found"


def test_create_order_api_rejects_empty_customer_name():
    app = create_app()
    client = app.test_client()

    response = client.post(
        "/orders",
        json={
            "customer_name": "",
            "items": ["Laptop"],
        },
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == "Customer name is required"


def test_create_order_api_rejects_empty_items():
    app = create_app()
    client = app.test_client()

    response = client.post(
        "/orders",
        json={
            "customer_name": "Alice",
            "items": [],
        },
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == "Order must contain at least one item"



def test_create_order_api_rejects_missing_customer_name():
    app = create_app()
    client = app.test_client()

    response = client.post(
        "/orders",
        json={"items": ["Laptop"]},
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == "Customer name must be a string"


def test_create_order_api_rejects_invalid_items_type():
    app = create_app()
    client = app.test_client()

    response = client.post(
        "/orders",
        json={
            "customer_name": "Alice",
            "items": "Laptop",
        },
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == "Items must be a list of strings"


def test_create_order_api_rejects_non_object_json():
    app = create_app()
    client = app.test_client()

    response = client.post(
        "/orders",
        json=["Alice", "Laptop"],
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == "A JSON object is required"


def test_update_order_status_api_rejects_missing_status():
    app = create_app()
    client = app.test_client()

    create_response = client.post(
        "/orders",
        json={
            "customer_name": "Alice",
            "items": ["Laptop"],
        },
    )

    assert create_response.status_code == 201
    order_id = create_response.get_json()["id"]

    response = client.patch(
        f"/orders/{order_id}/status",
        json={},
    )

    assert response.status_code == 400
    assert response.get_json()["error"] == "Valid status is required"

    get_response = client.get(f"/orders/{order_id}")
    assert get_response.get_json()["status"] == "Pending"



