from pathlib import Path

root = Path(__file__).resolve().parents[1]
lesson = root / "lessons/01-test-driven-development/19-test-coverage.md"

content = """# Step 19 — Test Coverage

## Main Idea

Test coverage measures which parts of application code execute during testing.

Passing tests and coverage are not the same thing.

- Passing tests check expected outcomes.
- Coverage measures executed code.

## Tool: pytest-cov

We installed pytest-cov and ran:

    python3 -m pytest --cov=src --cov-report=term-missing

## Practical Results

- Python: 3.11.0
- Tests passed: 14
- calculator.py: 6 statements, 0 missed, 100%
- tax_service.py: 3 statements, 0 missed, 100%
- Total: 9 statements, 0 missed, 100% statement coverage

## Understanding Coverage

Stmts = executable statements measured.
Miss = statements not executed.
Cover = percentage of statements executed.
Missing = lines not executed.

## Important Limitation

100% coverage does not guarantee bug-free software.

Tests may execute all statements without checking every
possible input, error condition, or boundary case.

## Connection to AI-Assisted Engineering

Coverage helps us identify untested areas after AI
generates or modifies code.

However, engineers must still review whether the tests
contain meaningful assertions.

## Key Memory

Tests passing = expected examples work.
Coverage = measured code executed.
Quality = meaningful tests plus engineering review.

## Next Step

Step 20 — Pre-flight Checklist.
"""

lesson.write_text(content, encoding="utf-8")
print(f"Wrote {lesson}")
