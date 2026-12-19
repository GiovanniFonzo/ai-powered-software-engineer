def create_order(customer_name: str, items: list[str]) -> dict:
    """Create a valid order with an initial Pending status."""

    if not customer_name.strip():
        raise ValueError("Customer name is required")

    if not items:
        raise ValueError("Order must contain at least one item")

    return {
        "customer_name": customer_name,
        "items": items,
        "status": "Pending",
    }


