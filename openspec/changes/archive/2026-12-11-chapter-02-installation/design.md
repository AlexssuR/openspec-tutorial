# Design

## Context

Chapter 2 follows the introduction to OpenSpec and prepares readers to use its CLI in subsequent chapters.

The tutorial uses a manual, agent-independent workflow. Readers execute commands themselves and use ChatGPT as a technical mentor.

## Goals / Non-Goals

**Goals:**
- Explain the prerequisites for installing OpenSpec.
- Present installation methods clearly.
- Provide commands that readers can execute.
- Explain how to verify a successful installation.
- Include practical troubleshooting guidance.

**Non-Goals:**
- Initialize an OpenSpec project.
- Create or implement an OpenSpec change.
- Explain advanced OpenSpec configuration.
- Depend on a particular AI coding agent.

## Decisions

### 1. Verify installation instructions against official documentation

Use the official OpenSpec documentation and the actual CLI behavior as references.

### 2. Separate prerequisites from installation

Explain the required environment before presenting installation commands.

### 3. Present installation methods separately

Clearly distinguish installation methods, their prerequisites, and their trade-offs.

### 4. Include verification commands

Show readers how to verify the executable, installed version, and CLI availability.

### 5. Include troubleshooting guidance

Address common issues such as missing executables, PATH configuration, and incompatible Node.js versions.

## Risks / Trade-offs

- Installation requirements can change between OpenSpec releases → Identify the documented version and verify current requirements.
- Different operating systems may require different instructions → Clearly identify platform-specific steps.
- Multiple installation methods may confuse beginners → Recommend a primary method and explain alternatives separately.