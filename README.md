
# OpenSpec Tutorial

A practical, hands-on tutorial for learning specification-driven development with OpenSpec.

## Project Objective

This project demonstrates how to use OpenSpec to plan, specify, implement, validate, and archive incremental changes.

The tutorial itself is developed using OpenSpec.

Each tutorial chapter represents an independent development milestone, tracked through Git branches, commits, and tags.

## Learning Approach

The tutorial follows an agent-independent workflow.

You will use:

- macOS
- Visual Studio Code
- Git
- OpenSpec CLI
- An external AI chat interface for guidance and content generation

This tutorial was written and tested with OpenSpec CLI version `2.3.0`. Run `openspec --version` to check your installed version. Newer versions may change commands or output.

All commands, file creation, editing, validation, and Git operations are performed manually.

AI coding-agent integrations are optional and are not required to complete the tutorial.

## Tutorial

The tutorial is maintained in [docs/tutorial.md](docs/tutorial.md).

Chapters:

1. Introduction to OpenSpec
2. Installation
3. Project Initialization
4. Creating Your First Change
5. Implementing a Change
6. Validating and Archiving Changes
7. Working with AI Agents

## Repository Structure

```text
openspec-tutorial/
├── README.md
├── docs/
│   └── tutorial.md
├── scripts/
│   ├── check_spec.py
│   └── test_check_spec.py
└── openspec/
    ├── config.yaml
    ├── specs/
    └── changes/
```

The OpenSpec directory structure follows the installed CLI version.

## Spec Checker

`scripts/check_spec.py` checks that each requirement uses MUST or SHALL and has at least one scenario with WHEN and THEN steps. It uses only the Python standard library.

```bash
python3 scripts/check_spec.py openspec/specs/tutorial-content/spec.md
python3 -m unittest discover scripts
```

## Git Navigation

Each completed tutorial chapter is merged into `main` and identified by a Git tag.

| Tag | Milestone |
|---|---|
| step-00 | Initial project setup |
| step-01 | Introduction |
| step-02 | Installation |
| step-03 | Project initialization |
| step-04 | First change |
| step-05 | Implementation |
| step-06 | Validation and archiving |
| step-07 | Working with AI agents |


Compare milestones using:

```bash
git diff step-00 step-01
```

Inspect the project history using:

```bash
git log --oneline --decorate --graph --all
```

## Development Methodology

Each tutorial chapter follows the OpenSpec workflow supported by the installed CLI version.

The general process includes:

1. Create a Git feature branch.
2. Create an OpenSpec change.
3. Define and review the change artifacts.
4. Validate the OpenSpec artifacts.
5. Implement the tutorial chapter.
6. Complete and archive the change.
7. Commit, merge, and tag the milestone.

Exact commands and artifact requirements are documented throughout the tutorial.

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.
