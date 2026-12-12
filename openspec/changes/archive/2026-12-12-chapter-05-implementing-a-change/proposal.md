# Proposal

## Why

Readers need to understand how an approved OpenSpec change becomes a completed implementation. In particular, they need to see how the specification remains the source of truth during implementation, rather than treating it as a document that is written once and then ignored.

## What Changes

- Add Chapter 5: Implementing a Change to the tutorial.
- Explain how to translate approved requirements and scenarios into implementation work.
- Demonstrate how to trace implementation tasks back to the existing specification.
- Explain how to update task checkboxes as work is completed.
- Show how to check the implementation against the requirements and scenarios.
- Clarify what to do when implementation reveals that the approved plan or specification needs revision.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

- `tutorial-content`: Add a requirement that implementation guidance connects the approved specification to implementation tasks and verification.

## Impact

- `docs/tutorial.md`
- `openspec/specs/tutorial-content/spec.md` through a change-local specification delta.
- No application code, external dependencies, or runtime behavior are affected.