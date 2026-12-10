# Proposal

## Why

Readers need a clear understanding of what OpenSpec is, why it is useful, and how its specification-driven workflow organizes development work. This chapter establishes the concepts and vocabulary needed to follow the practical exercises in the rest of the tutorial.

## What Changes

- Introduce OpenSpec and explain its purpose in specification-driven development.
- Explain the relationship between specifications, changes, and implementation.
- Describe the `spec-driven` workflow: proposal, specs, design, tasks, implementation, validation, and archiving.
- Explain the OpenSpec project directory structure and the purpose of its main folders and files.
- Introduce the structure of an individual change directory, including `README.md`, `.openspec.yaml`, and the artifacts created during the workflow.
- Explain that OpenSpec can be used independently of a specific AI coding agent, including a manual workflow where the developer runs commands and manages artifacts.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None.

This is a documentation-only change. The change configuration sets `skip_specs: true` because it introduces no new or modified software behavior.

## Impact

- `docs/tutorial.md`: Add the first chapter, "Introduction to OpenSpec".
- `openspec/changes/chapter-01-introduction/`: Store the proposal, design, and task artifacts for this chapter.
- No application code, APIs, runtime dependencies, or existing system behavior are affected.