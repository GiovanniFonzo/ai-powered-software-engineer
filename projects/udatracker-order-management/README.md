# Udatracker Order Management System

Course 1 final project: Test-Driven Development.

## Goal

Build an order management application using Python, pytest,
and Flask while following Red-Green-Refactor.

## Milestone 1 — Order Creation

Implemented create_order() with these rules:

- A new order starts with status Pending.
- Customer name is required.
- Whitespace-only customer names are rejected.
- At least one item is required.
- Invalid input raises ValueError.

## Testing

Run from this project directory:

    python3 -m pytest -v

Milestone 1 result:

    4 passed

## Next Milestones

1. Order identifiers and retrieval.
2. Order status updates.
3. Flask API endpoints.
4. Integration tests and coverage.
5. Pre-flight checks and GitHub Actions.

## Key Learning

Write tests first, implement the smallest solution,
and refactor without changing expected behavior.

## Milestone 2 — Order IDs, Storage and Retrieval

Each created order receives a UUID string.

The application provides:

- `create_order()` — creates an order with a unique ID.
- `save_order(orders, order)` — saves an order in a dictionary.
- `get_order_by_id(orders, order_id)` — retrieves an order or returns None.

Storage is in memory, so orders are not persisted between application runs.

### Test results

All 8 Udatracker tests passed.

### Key learning

Use tests to define business rules before implementation.
Use a fresh repository dictionary in each test to avoid shared state.

## Milestone 3 — Order Status Management

Implemented `update_order_status(orders, order_id, new_status)`.

Supported statuses:
- Pending
- Processing
- Shipped
- Delivered

Validation:
- Unknown order IDs raise `KeyError`.
- Invalid statuses raise `ValueError`.
- Invalid updates do not change the stored order.

Testing:
- All 11 unit tests pass.

The application currently uses in-memory storage.

## Milestone 4 — Flask REST API

Implemented three HTTP endpoints using Flask:

- POST /orders — Create and save an order (201 Created).
- GET /orders/<order_id> — Retrieve an order (200 OK or 404 Not Found).
- PATCH /orders/<order_id>/status — Update an order's status (200 OK).

### Validation

- Invalid order creation requests return HTTP 400.
- Invalid status updates return HTTP 400.
- Unknown order IDs return HTTP 404.
- Successful requests return JSON responses.

### Testing

- 11 order business-logic tests.
- 11 Flask API tests.
- All 22 tests passing.

### Installation

From the Udatracker project directory:

    python3 -m pip install -r requirements.txt

### Run tests

    python3 -m pytest -v

### Current limitations

Orders are stored in memory and do not persist across application restarts.
