# Proposal: Make the Tutorial Content Specification Measurable

## Why

The `tutorial-content` specification currently uses subjective wording such as "presents its subject clearly" and "logical learning sequence". It passes `openspec validate`, but nobody can check whether a chapter satisfies it. A specification that cannot be checked does not help reviewers or future changes.

## What Changes

- Rewrite the requirements for chapter organization, practical examples, implementation guidance, and change validation so that each one can be checked against the document.
- Add a requirement that every specification requirement has at least one scenario with WHEN and THEN steps.
- Add a small, dependency-free script that checks the structure of a specification file. Chapter 4 documents how to use it.
- Fix the gaps the new requirements expose: Chapter 1 and Chapter 5 have no checklist or references section, and section 5.7 ends mid-sentence.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `tutorial-content`: Replace subjective scenarios with measurable ones and add a requirement for specification structure.

## Impact

- `openspec/specs/tutorial-content/spec.md` (through this change's delta)
- `docs/tutorial.md` (Chapters 1, 4, and 5)
- `scripts/check_spec.py` and `scripts/test_check_spec.py` (new sample files)
- No application runtime behavior is affected.
