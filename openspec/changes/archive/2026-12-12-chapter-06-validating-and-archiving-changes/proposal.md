# Proposal

## Why

Readers need to understand how to close an OpenSpec change correctly. Completing the implementation is not the end of the workflow: the change must be reviewed, validated, and archived so that its accepted specification updates become part of the project's main specifications.

This chapter completes the workflow introduced throughout the tutorial and explains the difference between validating planning artifacts and verifying the actual implementation.

## What Changes

- Add Chapter 6: Validating and Archiving Changes to the tutorial.
- Explain how to review a completed change before closing it.
- Demonstrate how to validate OpenSpec artifacts using the CLI.
- Explain how to verify implementation results against requirements and scenarios.
- Demonstrate how to archive a completed change.
- Explain how archiving applies the change's specification delta to the main specification.
- Show how to confirm that the change has been archived successfully.
- Explain how Git commits and tags can preserve completed tutorial milestones.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `tutorial-content`: Add a requirement that the tutorial explains how to review, validate, and archive a completed change, including the relationship between specification deltas and the accepted main specification.

## Impact

- `docs/tutorial.md`
- `openspec/specs/tutorial-content/spec.md` through a change-local specification delta.
- No application code, external dependencies, or runtime behavior are affected.