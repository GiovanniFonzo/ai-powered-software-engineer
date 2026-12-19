import pytest

from src.orders import create_order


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


