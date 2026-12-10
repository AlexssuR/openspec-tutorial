# Design

## Context

The tutorial is maintained as a Markdown document at `docs/tutorial.md`. Each chapter is developed incrementally through a separate Git feature branch and an OpenSpec change.

The tutorial uses the `spec-driven` schema. Its artifacts are maintained manually by the developer, with ChatGPT acting as a technical mentor rather than an autonomous coding agent.

The chapter must reflect the behavior and terminology of the installed OpenSpec CLI version. Commands and directory structures must be verified against the actual CLI and its generated files.

## Goals / Non-Goals

**Goals:**
- Present concepts in an order that makes sense to readers who are new to OpenSpec.
- Explain the relationship between the project-level OpenSpec structure and individual change directories.
- Use concrete examples from this tutorial repository.
- Distinguish OpenSpec artifacts from Git files and ordinary project documentation.
- Establish terminology that will be used consistently throughout later chapters.

**Non-Goals:**
- Provide installation instructions in detail; these belong in Chapter 2.
- Explain project initialization step by step; this belongs in Chapter 3.
- Teach the complete change creation and implementation process; these belong in subsequent chapters.
- Depend on a particular AI coding agent, editor, or integration.
- Document every OpenSpec CLI command or advanced configuration option.

## Decisions

### 1. Use a progressive learning structure

Present the material in this order:
1. What OpenSpec is and the problem it addresses.
2. Specification-driven development and its benefits.
3. Core concepts: specifications, changes, and artifacts.
4. The `spec-driven` workflow and its lifecycle.
5. The OpenSpec project directory structure.
6. The structure of an individual change directory.
7. The manual, agent-independent way of working used in this tutorial.

**Rationale:** Readers need the conceptual model before learning individual commands and files.

### 2. Use the actual repository as the running example

Use directory trees and examples based on the tutorial repository. Clearly distinguish files generated during initialization from artifacts created later in a change.

**Rationale:** Concrete examples are easier to understand and can be verified against the repository.

### 3. Explain change metadata separately from change artifacts

Explain the purpose of:
- `README.md`: human-readable change overview.
- `.openspec.yaml`: change-specific metadata and configuration.
- `proposal.md`: motivation and scope.
- `design.md`: implementation approach.
- `tasks.md`: implementation checklist.
- `specs/`: specification deltas, when required.

**Rationale:** These files have different responsibilities and should not be confused.

### 4. Keep the tutorial agent-independent

Describe the developer as responsible for running CLI commands, creating and editing Markdown artifacts, reviewing content, validating changes, and managing Git operations.

ChatGPT provides explanations, drafts, and technical guidance but does not independently execute the workflow.

**Rationale:** The tutorial should teach OpenSpec itself rather than a particular AI-agent integration.

### 5. Verify version-dependent details