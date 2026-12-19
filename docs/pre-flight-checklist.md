# Pre-flight Checklist

Use this checklist before merging or releasing code.

## Git and Code Review

- [ ] Run git status.
- [ ] Review changes with git diff.
- [ ] Check that no unintended files are included.
- [ ] Review all AI-generated code before accepting it.

## Testing

- [ ] Run the complete pytest suite.
- [ ] Check important edge cases.
- [ ] Review test coverage and any uncovered behavior.
- [ ] Check that tests have meaningful assertions.

## Security and Integrations

- [ ] Check for exposed credentials or secrets.
- [ ] Verify input validation and error handling.
- [ ] Confirm critical integrations behave correctly.

## CI and Release

- [ ] Commit and push reviewed changes.
- [ ] Confirm GitHub Actions passes for the commit.
- [ ] Verify critical workflows before deployment.
- [ ] Approve the release.

## Key Memory

Pre-flight checklist = final verification before release.
