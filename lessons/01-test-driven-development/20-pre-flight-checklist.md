# Step 20 — Pre-flight Checklist

## Main Idea

A pre-flight checklist ensures software is reviewed,
tested, and verified before merging or releasing it.

## Why It Matters

Passing tests is important, but it does not guarantee
that all behavior, integrations, or security risks
have been checked.

## Practical Workflow

1. Inspect git status and git diff.
2. Run the full pytest suite.
3. Review coverage and important edge cases.
4. Review code for security issues.
5. Check external dependencies and error handling.
6. Commit and push.
7. Verify GitHub Actions.
8. Approve the change before deployment.

## Connection to AI-Assisted Engineering

AI can generate code quickly, but engineers remain
responsible for reviewing, testing, and accepting it.

## Connection to PHP Support Case System

Before release, verify case creation, validation,
case listing, case details, status updates,
missing case IDs, and saved data.

## Key Memory

Tests verify behavior.
Security checks reduce risk.
CI verifies committed changes.
Engineers approve releases.
