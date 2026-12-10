
# OpenSpec Tutorial

A practical guide to specification-driven development using OpenSpec.

## Table of Contents

1. [Introduction to OpenSpec](#1-introduction-to-openspec)
2. [Installation](#2-installation)
3. [Project Initialization](#3-project-initialization)
4. [Creating Your First Change](#4-creating-your-first-change)
5. [Implementing a Change](#5-implementing-a-change)
6. [Validating and Archiving Changes](#6-validating-and-archiving-changes)

---

## 1. Introduction to OpenSpec

### 1.1 What is OpenSpec?

OpenSpec is an open-source framework and command-line tool for **specification-driven development**. It helps developers and AI coding assistants organize software changes around clear specifications and structured planning artifacts.

Instead of jumping directly into implementation, OpenSpec encourages a more deliberate process:

1. Describe the change you want to make.
2. Define the expected behavior.
3. Plan the implementation.
4. Implement the change.
5. Validate the result.
6. Archive the completed change.

The goal is to make development work easier to understand, review, and track.

### 1.2 Why use specification-driven development?

In traditional development, a developer might receive a request, interpret it, and immediately start writing code. This can lead to misunderstandings, incomplete requirements, and implementation decisions that are difficult to review.

Specification-driven development introduces an explicit description of the intended behavior before implementation begins.

This provides several benefits:

- **Clarity:** Requirements and expected behavior are documented.
- **Traceability:** Changes can be connected to their proposals, specifications, and implementation tasks.
- **Reviewability:** The proposed approach can be reviewed before code is written.
- **Consistency:** A structured workflow helps developers follow the same process across changes.
- **Collaboration:** Developers and AI coding assistants can work from shared, documented expectations.

OpenSpec provides a structure for managing this process.

### 1.3 OpenSpec and AI coding assistants

OpenSpec is designed to work with AI-assisted development, but its workflow is not limited to a particular AI coding assistant.

You can use OpenSpec with a supported coding agent, or work manually:

- Run OpenSpec commands yourself.
- Create and edit Markdown artifacts in your editor.
- Ask ChatGPT to explain concepts, review requirements, or help draft artifacts.
- Review and execute implementation steps yourself.
- Use Git to manage branches, commits, and merges.

This tutorial follows the manual, agent-independent approach. You remain in control of the development environment and all commands. ChatGPT acts as a technical mentor, not an autonomous coding agent.

### 1.4 The three core concepts

To understand OpenSpec, start with three concepts.

**Specifications**

Specifications describe the expected behavior of a system. They define what the system is supposed to do, independently of the implementation details.

They are maintained in the project's `openspec/specs/` directory.

**Changes**

A change represents a proposed modification to the system. It groups the planning artifacts and specification updates associated with a particular piece of work.

Changes are maintained in `openspec/changes/` while they are active.

**Artifacts**

Artifacts are the documents used to describe and organize a change. In the default `spec-driven` workflow, these include:

- `proposal.md`: Why the change is needed and what it intends to accomplish.
- Specification deltas: New or modified requirements, when applicable.
- `design.md`: How the change will be approached.
- `tasks.md`: The implementation checklist.

These artifacts provide a documented path from an initial idea to a completed change.

### 1.5 The OpenSpec workflow

This tutorial uses the `spec-driven` workflow.

Its planning phase follows this sequence:

1. **Proposal:** Explain why the change is needed and define its scope.
2. **Specs:** Define new or modified requirements, when the change affects system behavior.
3. **Design:** Describe the technical approach.
4. **Tasks:** Break the implementation into manageable steps.

After planning, the developer implements the change, validates the result, and archives the completed change.

Not every change needs specification updates. For example, a documentation-only change does not introduce new system behavior. OpenSpec supports explicitly skipping specification deltas for this type of work.

We will explore each stage through practical exercises in the following chapters.

### 1.6 Understanding the OpenSpec directory structure

When OpenSpec is initialized in a project, it creates an `openspec/` directory.

The main structure used in this tutorial is:

```text
openspec/
├── config.yaml
├── specs/
└── changes/
    └── archive/
```

Each element has a specific purpose:

| Element | Purpose |
|---|---|
| `config.yaml` | Project-level OpenSpec configuration, including the selected workflow schema. |
| `specs/` | Contains the project's current specifications. |
| `changes/` | Contains changes currently being developed. |
| `changes/archive/` | Stores completed and archived changes. |

The `specs/` and `changes/` directories are central to the OpenSpec workflow: specifications describe the current expected behavior, while changes organize proposed modifications.

### 1.7 Understanding an individual change directory

When you create a new change, OpenSpec creates a dedicated directory for it.

For example, this tutorial uses the change `chapter-01-introduction`:

```text
openspec/
└── changes/
    └── chapter-01-introduction/
        ├── .openspec.yaml
        ├── README.md
        ├── proposal.md
        ├── design.md
        └── tasks.md
```

The initial directory contains the first two files. The remaining artifacts are created as the change progresses through the workflow.

Here is what each file does:

| File | Purpose |
|---|---|
| `README.md` | Human-readable overview and description of the change. |
| `.openspec.yaml` | Change-specific metadata and configuration, such as the workflow schema and whether specification updates are skipped. |
| `proposal.md` | Explains why the change is needed and what it will accomplish. |
| `design.md` | Documents the approach and important implementation decisions. |
| `tasks.md` | Lists the implementation work as trackable tasks. |

When specification updates are necessary, the change can also contain a `specs/` directory with specification delta files.

For example:

```text
chapter-example/
├── .openspec.yaml
├── README.md
├── proposal.md
├── specs/
│   └── example-capability/
│       └── spec.md
├── design.md
└── tasks.md
```

The exact contents depend on the change. A documentation-only change, such as this introductory chapter, can explicitly skip specification deltas.

**Important distinction:** The files in an active change directory are planning and implementation artifacts. After a change is completed and archived, its history is preserved in the archive, and applicable specification updates become part of the project's main specifications.

### 1.8 What comes next?

You now have the basic mental model:

- OpenSpec organizes specification-driven development.
- Specifications describe expected system behavior.
- Changes organize proposed modifications.
- Artifacts document the reasoning, requirements, design, and tasks.
- The CLI helps manage and validate the workflow.
- You can use OpenSpec manually without depending on a particular AI coding agent.

In the next chapter, we will install OpenSpec and verify that the command-line interface is ready to use.

## 2. Installation

*Chapter not yet implemented.*

## 3. Project Initialization

*Chapter not yet implemented.*

## 4. Creating Your First Change

*Chapter not yet implemented.*

## 5. Implementing a Change

*Chapter not yet implemented.*

## 6. Validating and Archiving Changes

*Chapter not yet implemented.*
