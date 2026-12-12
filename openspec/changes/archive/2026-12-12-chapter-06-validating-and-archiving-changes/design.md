# Design

## Context

Chapter 6 completes the OpenSpec workflow taught by this tutorial.

The previous chapters introduced OpenSpec, installation, project initialization, change planning, and implementation. Chapter 5 demonstrated how to use specifications to guide implementation and how to verify work against specification scenarios.

This chapter explains what happens after implementation is complete: reviewing the change, validating its artifacts, archiving it, and confirming that its specification delta has been incorporated into the accepted main specification.

The tutorial uses a manual, agent-independent workflow. Readers execute commands and inspect files themselves.

## Goals

- Explain the final review before a change is closed.
- Distinguish OpenSpec artifact validation from implementation verification.
- Demonstrate the relevant OpenSpec CLI commands.
- Explain what archiving does to the change directory and its specification delta.
- Show how to verify the archived change and updated main specification.
- Connect the completed workflow to the tutorial's Git milestone process.

## Implementation Approach

### 1. Review the Completed Change

Readers begin by reviewing the active change directory.

They check:
- The proposal, design, specification delta, and tasks.
- Whether the implementation work described by the tasks is complete.
- Whether the implementation has been checked against the relevant specification requirements and scenarios.
- Whether any discovered gaps or changes have been reflected in the planning artifacts.

The chapter uses the Chapter 5 change as the practical example.

### 2. Validate the OpenSpec Artifacts

Readers use the CLI to inspect change progress and validate the planning artifacts.

Example commands:

```bash
openspec status --change chapter-05-implementing-a-change
openspec validate chapter-05-implementing-a-change --strict
```

The chapter explains that these commands help check artifact completeness and structural consistency. They do not execute tests or independently establish that the implementation satisfies every requirement.

### 3. Verify the Implementation

Readers compare the completed work with the specification requirements and scenarios.

The chapter emphasizes two complementary checks:

- OpenSpec validation checks the planning artifacts.
- Manual review and appropriate project checks establish whether the actual implementation meets the expected outcomes.

Readers must not treat a successful validation command as proof of implementation correctness.

### 4. Archive the Change

Once the review and validation are complete, readers archive the change:

```bash
openspec archive chapter-05-implementing-a-change
```

The chapter explains that archiving applies the change's specification delta to the accepted main specification and moves the change directory into the archive.

The main specification is therefore updated as part of the archive process, rather than by manually copying the delta into it.

### 5. Confirm the Archive

Readers inspect the archived changes:

```bash
openspec list --archived
```

They also inspect the updated main specification:

```text
openspec/specs/tutorial-content/spec.md
```

The chapter explains how to confirm that the archived change is complete and that its accepted requirements are present in the main specification.

### 6. Preserve the Completed Milestone in Git

The tutorial uses a direct-to-main workflow. After confirming the archive and reviewing the repository state, readers commit the completed chapter and create a milestone tag.

The example follows the naming convention used throughout the tutorial:

- Commit message: `docs: add chapter 6 validating and archiving changes`
- Tag: `step-06`

The chapter explains that Git records the repository milestone, while OpenSpec records the change lifecycle and specification updates.

## Documentation Structure

The chapter will be added to `docs/tutorial.md` and cover:

1. Introduction to closing an OpenSpec change.
2. Reviewing the completed change.
3. Validating OpenSpec artifacts.
4. Verifying implementation against requirements and scenarios.
5. Archiving the change.
6. Understanding how specification deltas are applied.
7. Confirming the archive and updated main specification.
8. Committing and tagging the completed milestone.
9. Final tutorial checklist.

## Constraints

- The workflow must remain independent of any specific AI coding assistant.
- Examples must use the existing tutorial repository.
- The chapter must use the Chapter 5 change as its practical archive example.
- The accepted main specification must not be edited manually to simulate archiving.
- The chapter must distinguish artifact validation from implementation verification.
- Git milestone actions must remain separate from OpenSpec archive operations.

## Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Readers assume validation proves implementation correctness. | Explicitly distinguish artifact validation from implementation verification. |
| Readers archive before completing their review. | Provide a clear pre-archive review checklist. |
| Readers manually copy a delta into the main specification. | Explain that the archive operation applies the delta. |
| Readers assume archiving and Git commits are the same operation. | Explain the separate responsibilities of OpenSpec and Git. |
| Readers cannot confirm whether archiving succeeded. | Demonstrate the archived list and inspection of the main specification. |

## Completion Criteria

Chapter 6 is ready when its content satisfies the `Change Validation and Archiving` requirement and provides a practical, understandable workflow for reviewing, validating, archiving, and confirming a completed change.