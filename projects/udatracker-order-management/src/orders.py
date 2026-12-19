from uuid import uuid4


def create_order(customer_name: str, items: list[str]) -> dict:
    """Create a valid order with a unique ID and Pending status."""

    if not customer_name.strip():
        raise ValueError("Customer name is required")

    if not items:
        raise ValueError("Order must contain at least one item")

    return {
        "id": str(uuid4()),
        "customer_name": customer_name,
        "items": items,
        "status": "Pending",
    }

def save_order(orders: dict, order: dict) -> None:
    """Save an order using its unique ID."""
    orders[order["id"]] = order


def get_order_by_id(orders: dict, order_id: str) -> dict | None:
    """Return an order by ID, or None if it doesn't exist."""
    return orders.get(order_id)

def update_order_status(
    orders: dict,
    order_id: str,
    new_status: str,
) -> dict:
    """Update an existing order and return it."""

    order = get_order_by_id(orders, order_id)

    if order is None:
        raise KeyError("Order not found")

    allowed_statuses = {"Pending", "Processing", "Shipped", "Delivered"}

    if new_status not in allowed_statuses:
        raise ValueError("Invalid order status")

    order["status"] = new_status

    return order






     
