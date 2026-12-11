# Design

## Context

Chapter 3 follows the installation chapter and prepares readers to work with OpenSpec inside a project.

The tutorial uses a manual, agent-independent workflow. Readers execute commands themselves and use ChatGPT as a technical mentor. AI coding-tool integrations are optional and will be explained as an additional feature.

The tutorial repository was initialized during Step 00 with:

```bash
openspec init --tools none
```

This existing setup can serve as a practical reference for explaining the generated project structure without initializing the tutorial repository again.

## Goals / Non-Goals

**Goals:**
- Explain the purpose of project initialization.
- Demonstrate how to initialize OpenSpec in a project.
- Explain the `--tools none` option.
- Introduce optional AI-tool integrations and their installation scope.
- Describe the generated directory structure.
- Explain the purpose and basic structure of `openspec/config.yaml`.
- Show readers how to inspect the initialized project.

**Non-Goals:**
- Install OpenSpec CLI (covered in Chapter 2).
- Create or implement an OpenSpec change (covered in later chapters).
- Explain specification files and delta requirements (covered in Chapter 4).
- Configure a specific AI coding assistant.
- Explain advanced project configuration.

## Decisions

### 1. Demonstrate initialization in the project root

OpenSpec should be initialized from the root directory of the project.

The chapter will introduce:

```bash
openspec init
```

### 2. Keep the primary workflow agent-independent

The tutorial's primary initialization example will use:

```bash
openspec init --tools none
```

This creates the OpenSpec project structure without configuring AI-tool integrations.

### 3. Explain AI-tool integrations as optional

The chapter will explain that OpenSpec can install workflow files for supported AI coding tools.

It will distinguish between:
- Global installation: workflow files are installed on the user's machine and can be shared across projects.
- Project installation: workflow files are stored in the repository and can be shared with the team.

The chapter will refer readers to the official documentation for supported tools and current integration instructions.

### 4. Explain the generated directory structure

The chapter will describe the purpose of the main OpenSpec project files and directories:

- `openspec/config.yaml`
- `openspec/specs/`
- `openspec/changes/`
- `openspec/changes/archive/`

The explanation will focus on their roles rather than the detailed specification format.

### 5. Introduce project configuration

The chapter will explain that `openspec/config.yaml` selects the workflow schema and can optionally provide project context and artifact-specific rules.

Advanced configuration will remain out of scope.

### 6. Use the existing repository as a reference

The tutorial repository was already initialized in Step 00. The chapter will use its existing structure as an example and will not run initialization again in the tutorial repository.

## Risks / Trade-offs

- CLI behavior and integration options can change between releases → Link to the official setup and CLI documentation.
- Different AI tools use different integration mechanisms → Keep the explanation general and avoid maintaining a list of tool-specific commands.
- Beginners may confuse CLI installation with project initialization → Clearly explain the distinction between Chapters 2 and 3.
- Initialization may create additional tool-specific files → Identify these as optional integration files rather than mandatory OpenSpec project files.