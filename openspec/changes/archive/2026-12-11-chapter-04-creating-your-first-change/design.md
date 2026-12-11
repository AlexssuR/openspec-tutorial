# Design: Creating Your First Change

## Context

The first three chapters introduce OpenSpec, installation, and project initialization. Chapter 4 must bridge that introductory material and the implementation workflow covered in Chapter 5.

The tutorial repository will be used as the practical example throughout the chapter.

## Goals

- Explain the purpose of an OpenSpec change.
- Show how to create a change using the CLI.
- Explain the four artifacts in the spec-driven workflow.
- Teach readers to write requirements and scenarios.
- Explain the four specification delta operations.
- Demonstrate how to review a completed change.

## Non-Goals

- Implementing the proposed change.
- Completing the implementation workflow.
- Archiving the change.
- Explaining advanced OpenSpec configuration.

These subjects belong in subsequent chapters.

## Decisions

### Use One Continuous Example

Use a single change related to the tutorial project throughout the chapter. This will help readers understand how the artifacts relate to one another.

### Introduce Artifacts in Workflow Order

Explain the proposal first, followed by specifications and design, and finally tasks.

### Explain Specifications Through Examples

Show a complete example of a main specification, then explain how a delta specification proposes changes to it.

Cover ADDED, MODIFIED, REMOVED, and RENAMED operations.

### Keep the Exercise Manual

Readers will create and edit the files themselves, using the CLI and their editor. The tutorial will not depend on a particular AI coding assistant.

## Risks / Trade-offs

- **Too much information in one chapter:** Keep explanations concise and use the continuous example to connect concepts.
- **Confusion between main and delta specifications:** Show their directory locations and explain their different purposes.
- **Confusion between planning and implementation:** End the chapter with a completed, reviewed change and leave implementation to Chapter 5.

## Validation

Review the chapter against the installed OpenSpec CLI and official documentation. Ensure all example files follow the spec-driven schema and that the demonstrated commands are supported by the installed version.