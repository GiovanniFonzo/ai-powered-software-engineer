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
