# Design

## Context

Chapter 5 explains the implementation phase of the OpenSpec workflow.

The tutorial already has an accepted `tutorial-content` specification in `openspec/specs/tutorial-content/spec.md`. This change proposes an additional requirement through a change-local delta in `specs/tutorial-content/spec.md`.

The chapter must demonstrate that specifications remain relevant throughout implementation. They are not merely planning documents: their requirements define the expected outcomes, and their scenarios provide a basis for verification.

The tutorial uses a manual, agent-independent workflow. Readers execute commands, inspect files, edit content, and verify results themselves.

## Goals

- Explain the transition from an approved change to implementation.
- Demonstrate how to use the main specification and change-local delta together.
- Show how to translate requirements and scenarios into implementation tasks.
- Explain how to keep the task checklist synchronized with actual progress.
- Demonstrate verification against specification scenarios.
- Explain how to handle gaps or incorrect assumptions discovered during implementation.

## Implementation Approach

### 1. Understand the Specification Baseline

Readers first inspect the existing specification:

`openspec/specs/tutorial-content/spec.md`

They then inspect the change-local delta:

`openspec/changes/chapter-05-implementing-a-change/specs/tutorial-content/spec.md`

The chapter explains that the main specification represents the currently accepted requirements, while the delta represents the proposed additions or modifications for the active change.

Both provide context for implementation.

### 2. Translate Requirements into Work

Before editing project files, readers identify the requirements affected by the change and break the expected work into concrete tasks.

Each task should contribute to satisfying at least one requirement. Where useful, tasks should also identify the scenarios that will be used to verify the result.

The chapter uses the new requirement, **Implementation Guided by Specifications**, as its running example.

### 3. Implement Incrementally

Readers work through the tasks in order, inspecting the relevant files and making the required changes manually.

After completing a task, they update its checkbox in `tasks.md`. A task must not be marked complete merely because work has started; the expected result must exist.

### 4. Verify Against Requirements and Scenarios

Readers compare the implementation with the relevant specification requirements and scenarios.

Verification should establish that:

- The chapter explains how requirements lead to implementation tasks.
- It demonstrates how tasks relate to the specification.
- It explains how completed work is checked against scenarios.
- It describes how to respond when the specification proves incomplete or incorrect.

OpenSpec validation checks the structure and consistency of planning artifacts. It does not independently prove that the implementation satisfies every requirement. Readers must perform the relevant content review and checks themselves.

### 5. Handle Specification Gaps

If implementation reveals a missing, ambiguous, or incorrect requirement, readers must not silently change the intended behavior.

Instead, they should review the change, update the relevant planning artifacts, and adjust the implementation tasks before proceeding.

If the proposed behavior changes, the specification delta must be updated accordingly.

## Documentation Structure

The chapter will be added to `docs/tutorial.md` and cover:

1. Introduction to implementation.
2. The specification as the source of truth.
3. Connecting requirements, scenarios, and tasks.
4. Implementing tasks incrementally.
5. Keeping the task checklist accurate.
6. Verifying implementation against the specification.
7. Handling gaps and changes discovered during implementation.
8. Preparing for the validation and archive phase.

## Constraints

- The workflow must remain independent of any specific AI coding assistant.
- Examples must use the existing tutorial repository and its `tutorial-content` capability.
- The accepted main specification must not be edited directly during implementation.
- The change-local delta remains in the active change until the archive phase.
- Archiving and merging the delta into the main specification are covered in Chapter 6, not Chapter 5.

## Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Readers treat the specification as documentation to ignore after planning. | Repeatedly connect implementation tasks and verification to requirements. |
| Tasks become disconnected from requirements. | Explain traceability between requirements, scenarios, and tasks. |
| Readers mark tasks complete prematurely. | Require verification before checking off a task. |
| Implementation silently diverges from the specification. | Explain when and how to revise planning artifacts. |
| Readers confuse structural validation with implementation verification. | Clearly distinguish OpenSpec validation from checking actual results against scenarios. |

## Completion Criteria

Chapter 5 is ready when its content satisfies the new `Implementation Guided by Specifications` requirement and provides a practical, understandable manual implementation workflow.