# OpenSpec Tutorial

A practical guide to specification-driven development using OpenSpec.

## Table of Contents

1. [Introduction to OpenSpec](#1-introduction-to-openspec)
2. [Installation](#2-installation)
3. [Project Initialization](#3-project-initialization)
4. [Creating Your First Change](#4-creating-your-first-change)
5. [Implementing a Change](#5-implementing-a-change)
6. [Validating and Archiving Changes](#6-validating-and-archiving-changes)
7. [Working with AI Agents](#7-working-with-ai-agents)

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

**Naming note:** While a change is active, its directory uses the plain change name, such as `chapter-01-introduction`. When the change is archived, OpenSpec moves it into `openspec/changes/archive/` and prefixes the name with the archive date, such as `2026-12-10-chapter-01-introduction`. Chapter 6 explains archiving in detail.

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

### 1.9 Chapter Checklist

- [ ] You can describe what a specification, a change, and an artifact are.
- [ ] You can explain the propose, implement, validate, and archive workflow.
- [ ] You know where the OpenSpec files live in a project.

### 1.10 Official References

- [OpenSpec Quickstart](https://openspec.dev/docs/quickstart)
- [OpenSpec Concepts](https://openspec.dev/docs/concepts)

---

## 2. Installation

### 2.1 Introduction

Before using OpenSpec in a project, you need to install its command-line interface (CLI).

OpenSpec supports macOS, Linux, and Windows, with several installation methods. Instead of reproducing every installation command in this tutorial, we will use the official installation guide as the source for platform-specific instructions.

This keeps the tutorial focused on understanding the installation process and what to do after installation, while reducing the risk of outdated commands.

> **Important:** Installing OpenSpec makes the `openspec` command available on your machine. It does not initialize OpenSpec in a project. Project initialization is covered in Chapter 3.

### 2.2 Prerequisites and Installation Methods

The prerequisites depend on the installation method you choose.

The recommended standalone installer does not require Node.js. Other installation methods, such as npm, pnpm, Bun, and Yarn, require Node.js 22.20.0 or newer. Homebrew and Nix provide their own Node.js dependency.

Before choosing a method, consider the following:

- **Standalone installer:** Recommended for most users. It avoids requiring Node.js and installs the CLI directly.
- **Package managers:** Useful if you already manage command-line tools through npm, pnpm, Bun, Yarn Classic, or Homebrew.
- **Nix:** An option for users who manage their development environments with Nix.
- **Manual installation:** Available for users who prefer to download and install the executable themselves.

For the current installation commands, operating-system instructions, and supported alternatives, consult:

**[Official OpenSpec Installation Guide](https://openspec.dev/docs/installation)**

Follow the instructions for your operating system and chosen installation method.

### 2.3 Verifying the Installation

After installation, open a new terminal window if necessary and verify that the CLI is accessible.

First, check the installed version:

```bash
openspec --version
```

A successful installation prints the OpenSpec version.

Next, inspect the CLI information:

```bash
openspec version
```

This command provides more detail, including the version and installation method.

Finally, inspect the available commands:

```bash
openspec --help
```

The help output provides an overview of the CLI and its available commands.

If these commands work, OpenSpec is installed and accessible from your terminal.

### 2.4 Useful Tips After Installation

#### 2.4.1 Check which executable is being used

If you have installed OpenSpec more than once, your terminal might be using a different copy than you expect.

On macOS and Linux:

```bash
which -a openspec
```

On Windows PowerShell:

```powershell
where.exe openspec
```

These commands help identify multiple installations and possible `PATH` conflicts.

The detailed version command is also useful:

```bash
openspec version
```

It identifies how the currently running CLI was installed.

**Tip:** Avoid installing OpenSpec through multiple methods unless you have a specific reason. Keeping one installation makes updates and troubleshooting easier.

#### 2.4.2 Check for available updates

You can check whether a newer OpenSpec version is available:

```bash
openspec version --check
```

This checks for a newer release without installing it.

The update procedure depends on the installation method. Consult the official installation guide before updating.

For the standalone installation, the CLI provides:

```bash
openspec install
```

For package-manager installations, use the corresponding package manager to update OpenSpec.

#### 2.4.3 Understand the difference between CLI and workflow updates

OpenSpec has two related but distinct update operations:

- **CLI update:** Updates the OpenSpec executable itself.
- **Workflow update:** Refreshes OpenSpec's installed skills and instruction files.

The command:

```bash
openspec update
```

checks for a newer CLI version and refreshes the installed workflow files. The actual CLI upgrade procedure depends on how OpenSpec was installed.

For example:

- Standalone installation: `openspec install`
- Homebrew installation: `brew upgrade openspec`
- npm installation: update the global `@fission-ai/openspec` package using npm.

**Tip:** If you use an AI coding assistant, keep its OpenSpec workflow files up to date as well as the CLI.

#### 2.4.4 Enable shell autocompletion

OpenSpec supports shell completion for supported shells.

If you want to use tab completion when entering OpenSpec commands, consult the CLI documentation and run:

```bash
openspec completion --help
```

The CLI provides commands to generate, install, and uninstall completion scripts.

**Tip:** Shell completion is optional. It can make the CLI more convenient, but it is not required to follow this tutorial.

#### 2.4.5 Remember that installation is machine-wide

OpenSpec is installed once per machine, not separately for every project.

You can use the same CLI installation with multiple repositories. Each project that uses OpenSpec must still be initialized separately.

This distinction will become important in the next chapter.

### 2.5 Troubleshooting

#### 2.5.1 The `openspec` command is not found

The installation directory might not be included in your system's `PATH`.

Check the installation instructions for your chosen method. If the installer printed a command to update your `PATH`, make sure you followed it.

Open a new terminal after changing the environment configuration.

#### 2.5.2 The Node.js version is too old

If you chose a Node.js package-manager installation, check your version:

```bash
node --version
```

The current requirement is Node.js 22.20.0 or newer.

If your version is older, update Node.js or consider using the standalone installer instead.

#### 2.5.3 The wrong OpenSpec installation is running

If multiple installations exist, your `PATH` may prioritize an older copy.

Use the commands from section 2.4.1 to identify which executable is being used. Remove or adjust outdated installations as appropriate for the installation method.

For more installation-specific troubleshooting, refer to the [official installation guide](https://openspec.dev/docs/installation).

### 2.6 Installation Checklist

Before continuing, make sure that:

- [ ] OpenSpec has been installed using a supported method.
- [ ] The `openspec` command is accessible from your terminal.
- [ ] `openspec --version` prints a version number.
- [ ] `openspec version` identifies the running installation.
- [ ] `openspec --help` displays the CLI help.

You do not need to run `openspec init` yet. We will do that in the next chapter.

### 2.7 Official References

Installation methods and requirements can change between releases. Use the official documentation as the authoritative source:

- [OpenSpec Installation Guide](https://openspec.dev/docs/installation)
- [OpenSpec CLI Reference](https://openspec.dev/docs/cli)
- [OpenSpec GitHub Repository](https://github.com/Fission-AI/OpenSpec)
- [OpenSpec Releases](https://github.com/Fission-AI/OpenSpec/releases)

---

## 3. Project Initialization

### 3.1 Introduction

After installing the OpenSpec CLI, the next step is to initialize OpenSpec in a project.

Installation and initialization are two different operations:

- **Installation** makes the `openspec` command available on your machine.
- **Initialization** creates the OpenSpec structure inside a project and optionally configures integrations with AI coding tools.

This chapter explains how to initialize OpenSpec, understand the generated files and directories, and inspect the project configuration.

We will use the agent-independent approach throughout this tutorial. AI coding-tool integrations are optional and will be introduced separately.

### 3.2 Understanding Project Initialization

OpenSpec is designed to work within a project. Its specifications, changes, and configuration are normally stored alongside the project's source code.

Initializing OpenSpec creates an `openspec/` directory at the root of the project.

This directory provides a common location for:

- Project configuration.
- Specifications describing expected behavior.
- Changes currently being developed.
- Archived changes that have been completed.

Initialization does not create specifications or implement functionality. It prepares the project so that you can start using the OpenSpec workflow.

### 3.3 Initializing OpenSpec

#### 3.3.1 Initialize from the project root

Before initializing OpenSpec, navigate to the root directory of your project.

For example:

```bash
cd /path/to/your-project
```

Then run:

```bash
openspec init
```

The CLI starts the initialization process and, when running interactively, asks which AI coding tools you want to configure.

Follow the prompts to select the tools you use.

If you do not want to configure any AI coding tools, you can skip the selection process and initialize only the OpenSpec project structure:

```bash
openspec init --tools none
```

This is the command we use in this tutorial.

**Important:** Run initialization from the project root. Running it from a subdirectory can result in an incorrectly located or failed setup.

#### 3.3.2 Understanding AI-tool integrations

OpenSpec can install workflow instructions and skills for supported AI coding tools.

These integrations allow an AI assistant to understand and follow OpenSpec workflows, such as proposing changes, updating specifications, and implementing tasks.

They are optional. OpenSpec can be used without installing any AI-tool integration.

There are two main installation scopes:

**Global installation**

The workflow files are installed on your machine and can be shared across projects.

This is the default for new setups unless the selected tool or configuration requires another scope.

**Project installation**

The workflow files are stored in the repository and can be shared with other contributors.

To explicitly select project scope, use:

```bash
openspec init --scope project
```

You can also select specific tools without using the interactive picker:

```bash
openspec init --scope project --tools TOOL_ID
```

Replace `TOOL_ID` with a supported tool identifier. The available identifiers and integration instructions are maintained in the official documentation.

For this tutorial, we use `--tools none`, so neither global nor project-level AI-tool integration files are installed.

**Tip:** If you work on a team and want everyone to have the same committed workflow instructions, project scope may be more appropriate. If you work across several repositories on your own machine, global scope can avoid duplicating those files.

For supported tools and current integration options, consult the [official setup guide](https://openspec.dev/docs/setup).

#### 3.3.3 Re-running initialization

Initialization can be run again when necessary.

For example, you might want to add an AI-tool integration after initially using `--tools none`.

OpenSpec can refresh integrations that are already installed and add newly selected tools.

Before re-running initialization on an existing project, review the options and scope carefully, especially if you have modified integration files.

**Important:** Older OpenSpec projects may contain legacy generated files or OpenSpec marker blocks in files such as `CLAUDE.md` or `AGENTS.md`. Initialization can remove some of these. In particular, using `--force`, specifying tools, or running non-interactively can cause legacy cleanup to happen without asking for confirmation. Back up custom changes before re-running initialization on an older project.

### 3.4 Understanding the Generated Directory Structure

A typical initialized OpenSpec project has the following structure:

```text
your-project/
└── openspec/
    ├── config.yaml
    ├── specs/
    └── changes/
        └── archive/
```

Let's examine the purpose of each element.

#### 3.4.1 `openspec/config.yaml`

This is the main project configuration file.

It defines the workflow schema and can provide additional guidance for OpenSpec operations.

A basic configuration looks like this:

```yaml
schema: spec-driven
```

This selects the `spec-driven` workflow schema.

Additional settings can be introduced as the project requires them. We will explore these in the next section.

#### 3.4.2 `openspec/specs/`

This directory stores the project's specifications.

Specifications describe the expected behavior and requirements of the system.

A newly initialized project may have an empty `specs/` directory.

We will learn how to create and organize specifications in Chapter 4.

#### 3.4.3 `openspec/changes/`

This directory contains changes that are currently being planned or implemented.

Each change has its own directory containing the relevant planning artifacts and, when applicable, specification updates.

We will create our first change in Chapter 4.

#### 3.4.4 `openspec/changes/archive/`

Completed changes are stored here after they have been archived.

The archive preserves the history of completed work and its associated planning artifacts.

This allows the project to retain a record of how it evolved.

### 3.5 Understanding the Project Configuration

The `openspec/config.yaml` file controls how OpenSpec works within a project.

The main configuration fields include:

| Field | Purpose |
|---|---|
| `schema` | Selects the workflow schema used for new changes. |
| `context` | Provides project-wide information and guidance. |
| `rules` | Adds guidance for individual artifacts, such as proposals or tasks. |
| `operations` | Provides additional guidance for operations such as applying or archiving changes. |

The only required field in a basic configuration is `schema`.

For example:

```yaml
schema: spec-driven
```

You can optionally add project context:

```yaml
schema: spec-driven

context: |
  This project is a tutorial about OpenSpec.
  All examples should be understandable without an AI coding agent.
```

You can also define rules for specific artifacts:

```yaml
rules:
  proposal:
    - Keep proposals concise.
  tasks:
    - Break work into small, verifiable tasks.
```

The repository's own `openspec/config.yaml` uses all three fields. Its `context` states that tags are immutable and that documentation changes skip specification deltas. Its `rules` ask every proposal to name the chapter and tag it creates, and every task to end with a check a reviewer can run:

```yaml
context: |
  This repository is a documentation-only tutorial about OpenSpec.
  Each chapter is a Git tag milestone (step-00 onward). Never move or re-create an existing tag; put fixes in a new change.

rules:
  proposal:
    - State whether specification deltas are skipped, and why.
    - Name the chapter number and the tag it will create, if any.
  tasks:
    - Finish each task with a check a reviewer can run, such as openspec validate --all --strict or a search for a heading.
```

Run `openspec status` after editing the file to confirm that OpenSpec still reads it without errors. Rules shape the artifacts created by future changes, so they are most useful when they capture constraints the agent cannot infer from the code.

These are illustrative examples. You should only add context and rules that provide useful guidance to your project.

**Tip:** Keep the configuration concise. Avoid duplicating information that is already documented in your README or can be discovered by inspecting the project.

We will explore the specification format and how OpenSpec uses it in Chapter 4.

For the complete list of supported configuration fields, consult the [official configuration reference](https://openspec.dev/docs/configuration/config-yaml).

### 3.6 Inspecting an Initialized Project

After initialization, it is useful to inspect what OpenSpec created.

From the project root, run:

```bash
find openspec -type f | sort
```

On Windows PowerShell, you can use:

```powershell
Get-ChildItem openspec -Recurse -File
```

You can inspect the configuration file directly:

```bash
cat openspec/config.yaml
```

On Windows PowerShell:

```powershell
Get-Content openspec/config.yaml
```

You should be able to identify the configuration file and the directories used for specifications, active changes, and archived changes.

If you initialized with `--tools none`, you should not expect AI-tool integration files to have been installed.

### 3.7 Initialization Checklist

Before continuing, make sure that:

- [ ] OpenSpec has been initialized from the project root.
- [ ] The `openspec/` directory exists.
- [ ] The `openspec/config.yaml` file exists.
- [ ] The configuration contains the expected schema.
- [ ] The `specs/`, `changes/`, and `changes/archive/` directories are present.
- [ ] You understand that AI-tool integrations are optional.
- [ ] You understand the difference between global and project integration scopes.

At this point, your project is ready to use OpenSpec.

You have installed the CLI and initialized OpenSpec in your project. You are now ready to start managing changes.

In Chapter 4, we will create our first change, introduce the specification format, and work through the planning artifacts.

### 3.8 Official References

- [OpenSpec Setup Guide](https://openspec.dev/docs/setup)
- [OpenSpec CLI Reference](https://openspec.dev/docs/cli)
- [OpenSpec Project Configuration](https://openspec.dev/docs/configuration/config-yaml)
- [OpenSpec GitHub Repository](https://github.com/Fission-AI/OpenSpec)

---

## 4. Creating Your First Change

### 4.1 Introduction

OpenSpec projects evolve through changes. A change is a self-contained proposal for a piece of work. It records why the work is needed, what behavior or capability should change, how the work is expected to be approached, and which tasks are required.

In this chapter, we will create and plan our first change using the `spec-driven` schema.

By the end of the chapter, you will know how to:

- Create a change using the OpenSpec CLI.
- Understand the files and directories in a change.
- Write a proposal that explains the motivation and scope.
- Define requirements and scenarios in a specification delta.
- Distinguish current main specifications from proposed specification deltas.
- Understand the purpose of the design and tasks artifacts.
- Review and validate a planned change.

We will use the tutorial project itself as the practical example. Its first capability will be `tutorial-content`, which describes the expected organization and learning qualities of this documentation project.

**Scope of this chapter:** We will finish with a planned and validated change. Implementing the work is covered in Chapter 5; final validation and archiving are covered in Chapter 6.

### 4.2 Understanding a Change and Its Artifacts

An OpenSpec change groups the documents needed to plan one piece of work.

The default `spec-driven` schema uses four artifacts:

| Artifact | File or directory | Purpose |
|---|---|---|
| Proposal | `proposal.md` | Explains why the change is needed and what it intends to accomplish. |
| Specifications | `specs/<capability>/spec.md` | Defines the proposed behavior through requirements and scenarios. |
| Design | `design.md` | Describes how the change should be approached. |
| Tasks | `tasks.md` | Breaks the work into an implementation checklist. |

Each artifact has a distinct role:

- The **proposal** explains the motivation and scope.
- The **specification delta** describes what requirements are being added, modified, removed, or renamed.
- The **design** explains the approach and important decisions.
- The **tasks** organize the work needed to deliver the change.

The usual drafting order is proposal first, then specifications and design (either can come next), and tasks after both. The tasks depend on the proposal, specifications, and design being sufficiently clear.

A design is optional for changes that do not need one. In this tutorial, we include it so that readers can learn all four artifacts in the standard workflow.

### 4.3 Creating a Change

Active changes are stored in `openspec/changes/`.

The general command is:

```bash
openspec new change <change-name>
```

For this tutorial, create the change with a description and a goal:

```bash
openspec new change chapter-04-creating-your-first-change \
  --description "Add Chapter 4: Creating Your First Change." \
  --goal "Teach readers how to create, plan, specify, and validate their first OpenSpec change."
```

Use a short, descriptive name in kebab-case. The name becomes the change directory and is used in later CLI commands.

The `--description` option creates a human-readable `README.md` in the change directory. The `--goal` option records the goal in the change metadata. The CLI creates the change directory and its `.openspec.yaml` metadata file; it does not automatically write the proposal, specification, design, or tasks.

After running the command above, the initial structure is:

```text
openspec/
└── changes/
    └── chapter-04-creating-your-first-change/
        ├── .openspec.yaml
        └── README.md
```

The remaining artifacts are added as we plan the change.

**Tip:** Run OpenSpec commands from the project root so that the change is created under the intended `openspec/` directory.

### 4.4 The Proposal: Explaining Why and What

The proposal is the first planning artifact. It explains the problem or opportunity, the intended scope, and which capabilities are affected.

Create or open:

```text
openspec/changes/chapter-04-creating-your-first-change/proposal.md
```

A proposal normally contains these sections:

- **Why:** The problem or opportunity and why the change is needed.
- **What Changes:** A concise list of the proposed changes.
- **Capabilities:** The new capabilities being introduced and existing capabilities whose requirements will change.
- **Impact:** The parts of the project expected to be affected.

For our tutorial, the proposal explains why readers need to learn the change workflow and identifies `tutorial-content` as a new capability.

A simplified example is:

```markdown
# Proposal: Creating Your First Change

## Why

Readers know how to install and initialize OpenSpec, but have
not yet planned a change. They need a practical introduction
to the change workflow and its artifacts.

## What Changes

- Explain what an OpenSpec change is.
- Demonstrate creating a change with the CLI.
- Explain the proposal, specifications, design, and tasks.
- Introduce requirements, scenarios, and delta operations.
- Demonstrate reviewing and validating a planned change.

## Capabilities

### New Capabilities

- tutorial-content: Defines the organization and learning
  expectations of the OpenSpec tutorial.

### Modified Capabilities

## Impact

- docs/tutorial.md
- openspec/specs/tutorial-content/
- openspec/changes/
```

The `Capabilities` section is important: each new or modified capability listed there must have a corresponding specification delta, unless the change explicitly skips specifications because it has no specification-level behavior change.

Keep the proposal focused on why and what. Detailed design decisions belong in `design.md`, and implementation steps belong in `tasks.md`.

### 4.5 Specifications: Defining What Is Expected

Specifications describe the expected behavior or qualities of a capability. They should express requirements that can be reviewed or checked, rather than prescribing internal implementation steps.

A specification is organized around:

- A **capability**, which groups related behavior.
- **Requirements**, which state what must be true.
- **Scenarios**, which describe concrete situations and expected outcomes.

#### Main specifications and change specifications

OpenSpec keeps current specifications and proposed changes to those specifications in different locations.

**Main specifications** live in:

```text
openspec/specs/
```

They are the current, accepted specification for each capability.

**Specification deltas** live inside an active change:

```text
openspec/changes/<change-name>/specs/<capability>/spec.md
```

A delta describes only what the change proposes to do to a capability's current specification. It is not a second copy of the entire main specification.

At the beginning of this tutorial project, `openspec/specs/` is empty. Our first specification is therefore introduced as a delta in the Chapter 4 change.

Before archiving, the relevant structure looks like this:

```text
openspec/
├── specs/
│   └── (no main capability specifications yet)
└── changes/
    └── chapter-04-creating-your-first-change/
        └── specs/
            └── tutorial-content/
                └── spec.md
```

After the change is implemented and archived in Chapter 6, OpenSpec will apply the delta and create the main specification:

```text
openspec/
└── specs/
    └── tutorial-content/
        └── spec.md
```

This is why the two `specs/` directories are not interchangeable: the one under `changes/<change-name>/` contains proposed updates; the top-level one contains the current accepted specifications.

#### The structure of a specification

A main specification typically has a title, an optional purpose, and a `## Requirements` section.

For example, this is an illustrative main specification:

```markdown
# Tutorial Content Specification

## Purpose

Defines the organization and practical learning expectations
of the OpenSpec tutorial.

## Requirements

### Requirement: Chapter Organization

Each completed tutorial chapter MUST have a clear title,
an introduction, and logically organized sections.

#### Scenario: Reader opens a completed chapter

- **WHEN** a reader opens a completed tutorial chapter
- **THEN** the chapter presents its subject clearly
- **AND** its sections follow a logical learning sequence
```

A **requirement** states an expected behavior or constraint. Give it a descriptive name and write its description so that it can be evaluated.

A **scenario** describes one situation in which the requirement applies. Scenario headings must use four hash characters:

```markdown
#### Scenario: Reader opens a completed chapter
```

Scenarios use a Given/When/Then style:

- **GIVEN:** Establishes relevant initial context.
- **WHEN:** Describes the event or condition.
- **THEN:** Describes the expected outcome.
- **AND:** Adds another condition or outcome.

GIVEN is optional when no extra initial context is needed. A scenario should include a WHEN or GIVEN step and a THEN step.

#### Normative language

Use clear normative language in requirement descriptions:

- `MUST` or `SHALL` expresses a mandatory requirement.
- Avoid using `SHOULD` or `MAY` as substitutes for mandatory requirements. If something is optional or only recommended, describe that distinction explicitly so the requirement is not ambiguous.

Keep requirement descriptions concise and testable. Put examples, conditions, and alternative outcomes in scenarios rather than packing several behaviors into one long requirement.

#### Specification delta operations

A change proposes differences to the main specification using delta headings. OpenSpec supports four operations.

**ADDED Requirements** introduce new requirements. This is the operation used by our first capability. The following is the delta we create for the tutorial project:

```markdown
# Tutorial Content Specification

## Purpose

Defines the organization and practical learning expectations
of the OpenSpec tutorial.

## ADDED Requirements

### Requirement: Chapter Organization

Each completed tutorial chapter MUST have a clear title,
an introduction, and logically organized sections.

#### Scenario: Reader opens a completed chapter

- **WHEN** a reader opens a completed tutorial chapter
- **THEN** the chapter presents its subject clearly
- **AND** its sections follow a logical learning sequence

### Requirement: Practical Learning Examples

The tutorial MUST include practical examples for the OpenSpec
concepts it teaches.

#### Scenario: Reader learns an OpenSpec workflow

- **WHEN** a chapter introduces an OpenSpec concept or workflow
- **THEN** the chapter provides a relevant practical example
- **AND** the example is consistent with the documented behavior
```

Because `tutorial-content` is a new capability, its delta includes a `## Purpose` section. The purpose describes the capability and becomes the purpose of the main specification when the delta is archived.

**MODIFIED Requirements** change an existing requirement. Include the complete updated requirement and all its scenarios, not just the sentence that changed:

```markdown
## MODIFIED Requirements

### Requirement: Chapter Organization

Each completed tutorial chapter MUST have a clear title,
an introduction, logically organized sections, and a summary.

#### Scenario: Reader opens a completed chapter

- **WHEN** a reader opens a completed tutorial chapter
- **THEN** the chapter presents its subject clearly
- **AND** its sections follow a logical learning sequence
- **AND** it provides a summary of the key concepts
```

Use this only when the existing behavior described by that requirement is changing. The requirement name must match the existing main specification.

**REMOVED Requirements** remove an existing requirement. Include both a reason and migration guidance:

```markdown
## REMOVED Requirements

### Requirement: Legacy Chapter Format

The tutorial MUST use the legacy chapter format.

**Reason:** The tutorial has adopted a consistent chapter structure.

**Migration:** Update existing chapters to follow the new structure.
```

**RENAMED Requirements** change a requirement's name without changing its behavior. Use the FROM/TO format:

```markdown
## RENAMED Requirements

- FROM: `### Requirement: Chapter Organization`
- TO: `### Requirement: Tutorial Chapter Structure`
```

These examples explain the syntax. In a real change, use only the operations that apply. Do not add a MODIFIED, REMOVED, or RENAMED section merely to demonstrate it in a change that does not need that operation.

### 4.6 The Design: Explaining How

The design describes the approach for delivering the change. It records relevant context, important decisions, constraints, and trade-offs.

Create or open:

```text
openspec/changes/chapter-04-creating-your-first-change/design.md
```

A design commonly covers:

- **Context:** Existing conditions and constraints relevant to the change.
- **Goals / Non-Goals:** What the design aims to achieve and what is outside its scope.
- **Decisions:** Important choices and the reasons for making them.
- **Risks / Trade-offs:** Potential problems, limitations, or consequences.

The design should explain how the work will be approached without repeating the specification or becoming a line-by-line implementation guide.

A design is optional for a change that does not need one. We include it in this tutorial to demonstrate the complete planning workflow.

For our example, the design explains the chapter's learning sequence and why the tutorial uses one continuous example across the artifacts.

### 4.7 Tasks: Organizing the Work

The `tasks.md` artifact turns the planned change into a checklist of implementation work.

Create or open:

```text
openspec/changes/chapter-04-creating-your-first-change/tasks.md
```

Tasks should be specific, manageable, and connected to the proposal, specifications, and design.

For example:

```markdown
# Tasks

## 1. Explain the Change Workflow

- [ ] 1.1 Explain what an OpenSpec change is.
- [ ] 1.2 Demonstrate creating a change with the CLI.
- [ ] 1.3 Explain the purpose of the proposal.

## 2. Introduce the Planning Artifacts

- [ ] 2.1 Explain requirements and scenarios.
- [ ] 2.2 Explain main specifications and specification deltas.
- [ ] 2.3 Explain the design artifact.
- [ ] 2.4 Explain the tasks artifact.

## 3. Complete the Chapter

- [ ] 3.1 Add Chapter 4 to docs/tutorial.md.
- [ ] 3.2 Review the examples and command references.
```

The checkbox syntax records progress:

- `[ ]` means the task is not yet complete.
- `[x]` means the task has been completed.

Do not check a task simply because it has been planned. Check it when the corresponding work has actually been completed. We will use the checklist during implementation in Chapter 5.

### 4.8 Reviewing and Validating the Change

Before implementation, review the planning artifacts together:

1. Read `proposal.md` and confirm that the motivation and scope are clear.
2. Check that every capability listed in the proposal has a corresponding delta file, unless specifications are intentionally skipped.
3. Review the requirements and scenarios for clarity and testability.
4. Read `design.md` and confirm that the approach is consistent with the proposal and specifications.
5. Read `tasks.md` and confirm that it covers the work needed to deliver the change.

OpenSpec provides commands to inspect artifact progress and validate the change.

**Check artifact status:**

```bash
openspec status --change chapter-04-creating-your-first-change
```

This reports the completion state of the planning artifacts, such as proposal, specs, design, and tasks. It does not mean that every checkbox inside `tasks.md` has been completed.

**Validate the change:**

```bash
openspec validate chapter-04-creating-your-first-change --strict
```

Validation checks whether the change follows the expected OpenSpec structure and specification format. Strict validation also treats certain specification warnings as errors.

A successful validation means the change is structurally valid. It does not mean that the proposed work has been implemented or that its requirements have already been fulfilled.

If validation reports an error, correct the relevant artifact and run validation again.

Because this tutorial uses a manual, agent-independent workflow, you do not need to run an AI-agent instruction command such as `openspec instructions apply`. That command provides workflow instructions for an AI coding agent; it is not required when you are creating and reviewing the artifacts yourself.

### 4.9 Checking the Specification Structure

A specification can pass `openspec validate` and still be hard to test. The sample script `scripts/check_spec.py` adds three measurable checks to every requirement:

- its description uses MUST or SHALL;
- it has at least one scenario;
- every scenario has a `- **WHEN**` step and a `- **THEN**` step.

The script uses only the Python standard library:

```bash
python3 scripts/check_spec.py openspec/specs/tutorial-content/spec.md
python3 -m unittest discover scripts
```

The first command prints one line per problem and exits with status 1 when a problem is found. The second runs the unit tests, which cover a valid specification and one failing case for each rule.

Run the checker before you ask for review. It does not judge whether a scenario is correct; it only confirms that the scenario has the structure the rest of the workflow expects.

### 4.10 Chapter Checklist

By the end of this chapter, you should be able to:

- [ ] Explain what an OpenSpec change is.
- [ ] Create a change using the OpenSpec CLI.
- [ ] Explain the purpose of the proposal.
- [ ] Distinguish main specifications from change specification deltas.
- [ ] Write requirements and scenarios.
- [ ] Recognize ADDED, MODIFIED, REMOVED, and RENAMED operations.
- [ ] Explain the purpose of the design document.
- [ ] Organize implementation work using tasks.
- [ ] Check artifact status and validate a planned change.

At this point, the change should be planned and validated, but not yet implemented or archived.

### 4.11 What Comes Next?

We have created a change and documented why it is needed, what is expected, how the work should be approached, and which tasks need to be completed.

The next step is implementation.

In Chapter 5, we will work through the tasks in the change, update their checkboxes as work is completed, and compare the result with the requirements and design.

### 4.12 Official References

- [OpenSpec Quickstart](https://openspec.dev/docs/quickstart)
- [Spec-driven Schema](https://openspec.dev/docs/schemas/spec-driven)
- [OpenSpec CLI Reference](https://openspec.dev/docs/cli)
- [OpenSpec FAQ: Specs and Changes](https://github.com/Fission-AI/OpenSpec/blob/main/docs/faq.md)
- [OpenSpec GitHub Repository](https://github.com/Fission-AI/OpenSpec)

---

## 5. Implementing a Change

### 5.1 Introduction

In this chapter, we will implement the change created for Chapter 5 itself.

We have already prepared its planning artifacts: a proposal, specification delta, design, and tasks. Now we will use those artifacts to guide the implementation of the chapter.

Implementation is the stage where planned work becomes reality. The tasks describe what needs to be done, the design explains the intended approach, and the specifications define the expected results.

One principle is especially important:

**The specification remains the source of truth throughout implementation.**

It is not a document that we write during planning and then forget. We continually refer to it to understand what the implementation must achieve and to check whether the result satisfies the expected requirements.

This chapter follows a manual workflow. You will inspect files, make changes, and verify the results yourself. No specific AI coding assistant is required.

### 5.2 Understand the Specifications Before Implementing

Before starting implementation, inspect both the current specification and the delta belonging to the active change.

For our Chapter 5 change, these files are:

```text
openspec/
├── specs/
│   └── tutorial-content/
│       └── spec.md
└── changes/
    └── chapter-05-implementing-a-change/
        └── specs/
            └── tutorial-content/
                └── spec.md
```

They have different purposes:

- `openspec/specs/tutorial-content/spec.md` contains the currently accepted requirements.
- `openspec/changes/chapter-05-implementing-a-change/specs/tutorial-content/spec.md` contains the proposed changes for the active change.

Read them:

```bash
cat openspec/specs/tutorial-content/spec.md
```

```bash
cat openspec/changes/chapter-05-implementing-a-change/specs/tutorial-content/spec.md
```

The main specification gives you the existing expectations. The delta tells you what this change adds or modifies.

You should understand both before implementing anything.

Remember that the delta is not yet part of the accepted main specification. It remains in the active change until the change is completed and archived.

### 5.3 The Specification Guides Implementation

A specification describes expected outcomes through requirements and scenarios.

Requirements establish what the project MUST, SHOULD, or MAY do. Scenarios describe concrete situations that help determine whether those requirements are satisfied.

During implementation, use these artifacts to answer three questions:

1. What must the result achieve?
2. Which implementation tasks will help achieve it?
3. How will we verify that the result satisfies the expected behavior?

Consider the new requirement we introduced in Chapter 5:

**Implementation Guided by Specifications**

It contains three scenarios:

- Translating requirements into implementation tasks.
- Verifying an implementation against the specification.
- Handling a specification gap discovered during implementation.

These scenarios give us a practical guide for the work in this chapter.

During implementation, use the main specification as the accepted baseline and the change-local delta as the description of the proposed result. Do not confuse a proposed requirement with an already accepted project requirement. The delta becomes part of the main specification only when the change is archived.

### 5.4 Translate Requirements into Implementation Tasks

A requirement is not necessarily a task. It describes an expected outcome, while a task describes work that needs to be performed to achieve that outcome.

For example, consider this requirement:

> The tutorial MUST explain how to use approved specification requirements and scenarios to guide implementation tasks and verify the completed work.

We can break it down into smaller implementation activities:

| Specification requirement or scenario | Implementation task |
|---|---|
| Implementation Guided by Specifications | Add an explanation of how specifications guide implementation. |
| Translating requirements into implementation tasks | Include a practical requirement-to-task mapping. |
| Verifying an implementation against the specification | Explain how to review completed work against scenarios. |
| Implementation reveals a specification gap | Document how to revise planning artifacts when necessary. |

This relationship is important. Every task should contribute to satisfying one or more requirements.

The reverse is also useful: when reviewing a requirement, you should be able to identify which tasks address it.

This is called traceability. It helps prevent requirements from being overlooked and tasks from becoming unrelated to the intended outcome.

### 5.5 Implement Tasks Incrementally

Once you understand the requirements and have a clear implementation plan, work through `tasks.md`.

Inspect the task list:

```bash
cat openspec/changes/chapter-05-implementing-a-change/tasks.md
```

Tasks should be completed in manageable steps.

For this tutorial change, implementation means adding the Chapter 5 content to `docs/tutorial.md`. The tasks describe the sections and explanations that need to be written.

A practical workflow is:

1. Select the next incomplete task.
2. Review the relevant requirement and scenario.
3. Make the corresponding change.
4. Check that the result meets the intended expectation.
5. Mark the task complete in `tasks.md`.

For example, after writing the section explaining the difference between the main specification and a change-local delta, you can mark the corresponding task as complete.

Do not mark a task complete just because you started working on it. Complete the work and check the result first.

Keep the task checklist accurate. It is a record of implementation progress, not simply a list of intentions.

### 5.6 Keep the Design and Specification Aligned

The design describes the implementation approach, while the specification defines the expected results.

They complement each other, but they are not interchangeable.

A design decision explains how we intend to implement something. A specification requirement explains what the result must satisfy.

During implementation, refer to both:

- Use the specification to determine whether the result meets the required expectations.
- Use the design to understand the planned approach and the decisions behind it.

Sometimes implementation reveals that the original design is impractical or that an assumption was incorrect.

When this happens, review the situation before changing direction. Update the design and affected tasks when the implementation approach changes.

If the expected behavior itself needs to change, update the specification delta as well.

Never silently implement something that contradicts the specification.

### 5.7 Verify the Implementation Against Scenarios

Completing tasks does not automatically mean that the requirements have been satisfied.

You must check the actual result against the relevant scenarios.

For example, our `Implementation Guided by Specifications` requirement includes this scenario:

**Scenario: Verifying an implementation against the specification**

- WHEN a reader completes an implementation task
- THEN the reader can check the result against the relevant specification scenarios
- AND identify any requirement that remains unsatisfied

For our tutorial chapter, this means reviewing the actual content and asking:

- Does it explain how to translate requirements into implementation tasks?
- Does it show how tasks relate to the specification?
- Does it explain how to verify completed work against scenarios?

If the answer to any of these questions is no, the implementation is incomplete, even when every task is checked off.

### 5.8 Chapter Checklist

- [ ] You can explain why tasks alone do not prove that requirements are met.
- [ ] You can trace each task to a requirement in the specification.
- [ ] You know how to check completed work against each scenario.
- [ ] You know that design and specification must stay aligned during implementation.

### 5.9 Official References

- [OpenSpec Quickstart](https://openspec.dev/docs/quickstart)
- [OpenSpec CLI Reference](https://openspec.dev/docs/cli)
- [OpenSpec Spec-Driven Schema](https://openspec.dev/docs/schemas/spec-driven)

## 6. Validating and Archiving Changes

### 6.1 Introduction

In the previous chapters, we created an OpenSpec change, defined its requirements, and used those requirements to guide implementation.

There is one final stage in the workflow: confirming that the change is complete, validating its planning artifacts, and archiving it.

Archiving is important because it closes the change and incorporates its specification delta into the project's accepted specifications. The archived change also remains available as a record of the work.

This chapter covers the final steps of the OpenSpec workflow:

- Review the completed implementation against the specification.
- Confirm that all implementation tasks are complete.
- Validate the change's planning artifacts.
- Generate implementation instructions for an AI coding agent (optional).
- Archive the change.
- Verify that the specification delta has been applied.
- Commit and tag the completed milestone in Git.

### 6.2 Understand What Must Be Validated

Before archiving a change, it is important to distinguish between two different types of validation.

**OpenSpec artifact validation**

OpenSpec checks the structure and consistency of the change's planning artifacts. This includes the proposal, specification delta, design, and tasks.

For example, validation can detect problems such as incorrectly structured requirements or missing scenarios.

**Implementation verification**

This is a review of the actual work performed. You must check whether the implementation satisfies the requirements and scenarios defined in the specification.

OpenSpec artifact validation does not independently prove that the implementation is correct.

For our tutorial project, implementation verification means reviewing the completed chapter and checking that it satisfies the `tutorial-content` specification.

Both types of checks are necessary before archiving.

### 6.3 Review the Completed Change

Start by reviewing the change's implementation and planning artifacts.

For a documentation change, check that:

- The chapter covers the requirements defined in the specification.
- The examples and commands are accurate.
- The content follows the approved design.
- All implementation tasks have actually been completed.
- The Markdown structure and links are correct.
- No unresolved work remains.

Open the change's `tasks.md` and make sure every completed task is marked with `[x]`.

Do not mark a task as complete simply because the corresponding work has started. Review the result first.

The task checklist is a record of implementation progress, so it must reflect the actual state of the work.

### 6.4 Validate the Change with OpenSpec

Once the review is complete, run the strict validation command.

```bash
openspec validate CHANGE_ID --strict
```

Replace `CHANGE_ID` with the identifier of your active change.

For this tutorial's final chapter, the command is:

```bash
openspec validate chapter-06-validating-and-archiving-changes --strict
```

A successful result confirms that OpenSpec considers the change's artifacts valid.

Next, check the artifact status:

```bash
openspec status --change chapter-06-validating-and-archiving-changes
```

The output should report that all required planning artifacts are complete.

Remember that these commands serve different purposes:

- `openspec validate` checks the consistency of the artifacts.
- `openspec status` reports the completion status of the planning artifacts.
- Reviewing the implementation against the specification confirms whether the actual work meets the expected requirements.

Do not confuse a successful validation result with proof that the implementation is correct.

### 6.5 Generate Instructions for an AI Coding Agent (Optional)

OpenSpec can generate structured implementation instructions from a change's planning artifacts.

Run:

```bash
openspec instructions apply --change CHANGE_ID --json
```

For example:

```bash
openspec instructions apply --change chapter-06-validating-and-archiving-changes --json
```

The command generates JSON containing instructions and context that an AI coding agent can use to implement the change.

The generated information brings together the planning artifacts:

- **Proposal:** Explains why the change is needed and what it intends to accomplish.
- **Specifications:** Define the expected behavior through requirements and scenarios.
- **Design:** Describes the intended approach and constraints.
- **Tasks:** Provide the implementation checklist.

This gives an AI coding agent structured guidance based on the project's specifications instead of relying only on a short natural-language prompt.

The command does not implement the change, modify project files, or archive it. It generates instructions for an agent to use.

**Note:** This step is optional. Developers following a manual workflow can review the planning artifacts and implement the tasks themselves without generating agent instructions.

### 6.6 Archive the Change

Once the implementation and planning artifacts have been reviewed, the change is ready to be archived.

Run:

```bash
openspec archive CHANGE_ID
```

For the current chapter:

```bash
openspec archive chapter-06-validating-and-archiving-changes
```

OpenSpec validates the change before archiving. It then presents the proposed specification updates and asks for confirmation.

Review the proposed updates carefully before confirming.

**Important:** If you decline the confirmation to apply specification updates, OpenSpec can still archive the change without updating the main specifications. If you want the delta incorporated, review the proposed updates and confirm them.

**What happens during archiving?**

Archiving performs two important operations:

1. It applies the change's specification delta to the corresponding main specification.
2. It moves the complete change directory into `openspec/changes/archive/`.

For example, when Chapter 5 was archived, its delta was applied to:

```text
openspec/specs/tutorial-content/spec.md
```

The change directory was moved into a dated archive location similar to:

```text
openspec/
├── changes/
│   ├── archive/
│   │   └── YYYY-MM-DD-chapter-05-implementing-a-change/
│   │       ├── proposal.md
│   │       ├── design.md
│   │       ├── tasks.md
│   │       └── specs/
│   │           └── tutorial-content/
│   │               └── spec.md
│   └── ...
└── specs/
    └── tutorial-content/
        └── spec.md
```

The date in the archive directory name is generated when the change is archived.

The specification delta is retained in the archived change as part of its history. Its requirements are also incorporated into the main specification when the update is confirmed.

This gives the project two useful records:

- `openspec/specs/` contains the currently accepted requirements.
- `openspec/changes/archive/` preserves the history of completed changes and their planning artifacts.

**Important:** Do not use `--skip-specs` when the change contains a specification delta that must be applied. That option is intended for changes that should be archived without updating the main specifications.

### 6.7 Verify the Archive

After archiving, verify that the change was moved successfully.

**List the archived changes:**

```bash
openspec list --archived
```

The completed change should appear in the list with a completed status.

**Validate archived task checklists:**

```bash
openspec validate --archived
```

This command checks that archived changes have all their task checkboxes completed. It is a useful safeguard against archiving changes with unfinished tasks.

Unlike regular change validation, this command does not validate specification deltas. Those updates have already been handled during archiving.

**Inspect the archived files:**

```bash
find openspec/changes/archive -type f | sort
```

**Inspect the main specification:**

```bash
cat openspec/specs/tutorial-content/spec.md
```

Confirm that the requirements introduced by the archived change are now present in the main specification.

This is an important part of the workflow: the delta is no longer just a proposal. Its requirements have become part of the accepted specification.

### 6.8 Commit and Tag the Completed Milestone

OpenSpec manages specifications and change history. Git manages the version history of the repository.

Archiving a change does not automatically commit or push anything to Git.

After confirming that the archive and specification updates are correct, review the repository:

```bash
git status
```

Stage the completed chapter and OpenSpec changes:

```bash
git add docs/tutorial.md openspec/
```

Create a commit:

```bash
git commit -m "docs: add chapter 6 validating and archiving changes"
```

Create the milestone tag:

```bash
git tag -a step-06 -m "Step 06: Validating and archiving changes"
```

Push the commit and tag:

```bash
git push origin main
git push origin step-06
```

Verify the result:

```bash
git status
git log -1 --oneline --decorate
git show step-06 --no-patch
git ls-remote origin refs/tags/step-06
```

The working tree should be clean, `main` should point to the completed commit, and the `step-06` tag should be available on the remote repository.

### 6.9 Chapter Checklist

Before considering a change complete, confirm that:

- [ ] The implementation has been reviewed against the specification.
- [ ] All implementation tasks are marked complete.
- [ ] Strict OpenSpec validation passes.
- [ ] All planning artifacts are complete.
- [ ] The change has been archived.
- [ ] The specification delta has been applied to the main specification.
- [ ] The archived change appears in the archive list.
- [ ] Archived task validation passes.
- [ ] The completed work has been committed to Git.
- [ ] The milestone tag has been created and pushed.
- [ ] The working tree is clean.

### 6.10 What's Next?

You have now completed the six chapters of this tutorial.

You have learned how to install OpenSpec, initialize a project, create and plan a change, use specifications to guide implementation, and finally validate and archive completed work. Chapter 7 shows how these same steps work when an AI coding agent does part of the work.

The central idea is that specifications remain relevant throughout the entire development lifecycle. They define what the work should achieve, guide implementation, and provide the basis for reviewing the result.

A completed change is not just code or documentation that happens to work. It is work that has been planned, implemented, checked against its requirements, and incorporated into the project's accepted specifications.

### 6.11 Official References

- [OpenSpec Quickstart](https://openspec.dev/docs/quickstart)
- [OpenSpec CLI Reference](https://openspec.dev/docs/cli)
- [OpenSpec Spec-Driven Schema](https://openspec.dev/docs/schemas/spec-driven)
- [OpenSpec GitHub Repository](https://github.com/Fission-AI/OpenSpec)

---

## 7. Working with AI Agents

### 7.1 Introduction

The earlier chapters do not depend on any AI coding agent. You can run every OpenSpec command yourself. In practice, many developers ask an agent to do part of the work: draft a proposal, implement tasks, or review a change.

This chapter shows the real situations where you use OpenSpec with an agent, and what you must still check yourself.

The rule for every scenario is the same: **the agent proposes, the developer decides.**

### 7.2 Scenario 1: Turning a Request into a Proposal

**Trigger:** a stakeholder asks for a change in one sentence, such as "add a checklist to every chapter."

**OpenSpec commands:**

```bash
openspec new change add-chapter-checklists
openspec status --change add-chapter-checklists
openspec instructions proposal --change add-chapter-checklists
```

**What the agent may do:** read the proposal instructions and draft `proposal.md`, including the Why, What Changes, Capabilities, and Impact sections.

**What you must check:** the Why section matches the real need, the scope excludes what you did not agree on, and the capabilities name specifications that exist (or are intentionally new).

### 7.3 Scenario 2: Implementing Tasks from Apply Instructions

**Trigger:** the proposal, design, and tasks are approved and you want the agent to implement them.

**OpenSpec commands:**

```bash
openspec instructions apply --change add-chapter-checklists --json
```

The JSON output lists the change context, the remaining tasks, and the files to read. Give this output to the agent instead of a free-form description.

**What the agent may do:** complete one task at a time and tick off each finished item in `tasks.md`.

**What you must check:** each change matches the requirement it implements, and the agent did not start tasks outside the approved list.

### 7.4 Scenario 3: Reviewing Agent Output Against Scenarios

**Trigger:** the agent reports that all tasks are done.

**OpenSpec commands:**

```bash
openspec validate add-chapter-checklists --strict
```

**What the agent may do:** list, for each scenario in the spec delta, the file and section that satisfies it.

**What you must check:** the listed evidence is real. Open the file and confirm the WHEN and THEN steps. A checked task is not proof that a scenario holds (see [5.7](#57-verify-the-implementation-against-scenarios)).

### 7.5 Scenario 4: Handling a Specification Gap

**Trigger:** while implementing, the agent finds a case that the specification does not cover, or two scenarios contradict each other.

**What the agent should do:** stop and report the gap. It must not silently decide the behavior.

**What you do:** update the change's `specs/` delta or `design.md` first, validate again, and then let the agent continue:

```bash
openspec validate add-chapter-checklists --strict
```

The specification is the place where the decision is recorded. A decision made only in chat is lost when the session ends.

### 7.6 Scenario 5: Archiving Completed Work

**Trigger:** every task is done and reviewed.

**OpenSpec commands:**

```bash
openspec archive add-chapter-checklists --yes
openspec validate --all --strict
```

**What the agent may do:** run the archive command and summarize the result.

**What you must check:** the accepted specification in `openspec/specs/` now contains the intended behavior, and the change moved to `openspec/changes/archive/`. Review the diff before you commit it.


### 7.7 Chapter Checklist

- [ ] You can name the five situations where an agent helps with an OpenSpec change.
- [ ] You know which parts of each scenario the agent may do and which parts you must check.
- [ ] You know how to record a specification gap so the decision survives the session.
- [ ] You can explain when not to use an agent.

### 7.8 Official References

- [OpenSpec Quickstart](https://openspec.dev/docs/quickstart)
- [OpenSpec CLI Reference](https://openspec.dev/docs/cli)
- [OpenSpec GitHub Repository](https://github.com/Fission-AI/OpenSpec)
