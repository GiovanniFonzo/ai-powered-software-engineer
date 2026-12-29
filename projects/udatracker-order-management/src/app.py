from flask import Flask, jsonify, request

from src.orders import (
    create_order,
    save_order,
    get_order_by_id,
    update_order_status,
)


def create_app() -> Flask:
    """Create and configure the Udatracker Flask application."""

    app = Flask(__name__)
    orders = {}

    @app.post("/orders")
    def create_order_endpoint():
        """Create a new order from JSON input."""

        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({"error": "A JSON object is required"}), 400

        customer_name = data.get("customer_name")
        items = data.get("items")

        if not isinstance(customer_name, str):
            return jsonify({"error": "Customer name must be a string"}), 400

        if (
            not isinstance(items, list)
            or not all(isinstance(item, str) for item in items)
        ):
            return jsonify({"error": "Items must be a list of strings"}), 400

        try:
            order = create_order(
                customer_name=customer_name,
                items=items,
            )
        except ValueError as error:
            return jsonify({"error": str(error)}), 400

        save_order(orders, order)

        return jsonify(order), 201

    @app.get("/orders/<order_id>")
    def get_order_endpoint(order_id: str):
        """Retrieve an order by its ID."""

        order = get_order_by_id(orders, order_id)

        if order is None:
            return jsonify({"error": "Order not found"}), 404

        return jsonify(order), 200

    @app.patch("/orders/<order_id>/status")
    def update_order_status_endpoint(order_id: str):
        """Update an existing order's status."""

        data = request.get_json()

        if not isinstance(data, dict) or not isinstance(data.get("status"), str):
            return jsonify({"error": "Valid status is required"}), 400

        try:
            updated_order = update_order_status(
                orders,
                order_id,
                data["status"],
            )
        except KeyError:
            return jsonify({"error": "Order not found"}), 404
        except ValueError:
            return jsonify({"error": "Invalid order status"}), 400

        return jsonify(updated_order), 200


    return app
