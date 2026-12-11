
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

## Chapter 2: Installation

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


## 3. Project Initialization

*Chapter not yet implemented.*

## 4. Creating Your First Change

*Chapter not yet implemented.*

## 5. Implementing a Change

*Chapter not yet implemented.*

## 6. Validating and Archiving Changes

*Chapter not yet implemented.*
