# Design: Measurable Specification and Checker Script

## Context

The checker must work with only the Python standard library, so readers do not need to install anything beyond Python 3. It reads Markdown specification files with the structure used by this tutorial: `### Requirement:` headings, `#### Scenario:` headings, and `- **WHEN**` / `- **THEN**` steps.

## Decisions

- The script checks structure, not meaning. It verifies that each requirement contains `MUST` or `SHALL`, that each requirement has at least one scenario, and that each scenario has a WHEN step and a THEN step. Meaning still needs human review, and the tutorial says so.
- The script exits with status 1 and prints one line per problem, so it can be used in a pre-commit hook or CI job.
- Tests use `unittest` from the standard library and cover one passing and one failing case for each rule.
- Requirements are rewritten as `MODIFIED` deltas so that the history of the tutorial's specification remains visible in the archive.

## Trade-offs

- A structural checker cannot prove that a chapter teaches a requirement well. The measurable scenarios reduce this gap but do not remove it.
