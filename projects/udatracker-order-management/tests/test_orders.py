import pytest

from src.orders import create_order, save_order, get_order_by_id


def test_create_order_sets_pending_status():
    order = create_order(
        customer_name="Alice",
        items=["Laptop"],
    )

    assert order["customer_name"] == "Alice"
    assert order["items"] == ["Laptop"]
    assert order["status"] == "Pending"

def test_create_order_rejects_empty_customer_name():
    with pytest.raises(ValueError):
        create_order(customer_name="", items=["Laptop"])


def test_create_order_rejects_empty_items():
    with pytest.raises(ValueError):
        create_order(customer_name="Alice", items=[])


def test_create_order_rejects_whitespace_customer_name():
    with pytest.raises(ValueError):
        create_order(customer_name="   ", items=["Laptop"])


def test_create_order_assigns_order_id():
    order = create_order(
        customer_name="Alice",
        items=["Laptop"],
    )

    assert "id" in order
    assert isinstance(order["id"], str)
    assert len(order["id"]) > 0

def test_create_order_generates_unique_ids():
    first_order = create_order(
        customer_name="Alice",
        items=["Laptop"],
    )

    second_order = create_order(
        customer_name="Bob",
        items=["Mouse"],
    )

    assert first_order["id"] != second_order["id"]

def test_save_and_retrieve_order():
    orders = {}

    order = create_order(
        customer_name="Alice",
        items=["Laptop"],
    )

    save_order(orders, order)

    retrieved_order = get_order_by_id(orders, order["id"])

    assert retrieved_order == order


def test_get_order_by_id_returns_none_for_unknown_id():
    orders = {}

    result = get_order_by_id(orders, "unknown-id")

    assert result is None
