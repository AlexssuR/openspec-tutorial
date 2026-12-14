# tutorial-content Specification

## Purpose

Defines the organization and practical learning expectations of the OpenSpec tutorial.
## Requirements
### Requirement: Chapter Organization

Each tutorial chapter MUST begin with a level-2 heading in the form `## N. Title`, MUST begin its section list with an `N.1 Introduction` section, and MUST contain a `Chapter Checklist` section and an `Official References` section.

#### Scenario: Chapter has the required sections

- **WHEN** a tutorial chapter is checked for structure
- **THEN** the chapter contains an `Introduction` section, a `Chapter Checklist` section, and an `Official References` section

#### Scenario: Section numbers are sequential

- **WHEN** the section numbers of a chapter are read in document order
- **THEN** each number has the form `N.M` without a trailing period
- **AND** the minor numbers increase by one without gaps

### Requirement: Practical Learning Examples

The tutorial MUST show each OpenSpec CLI command that it introduces in a fenced `bash` code block, at least once in the chapter where the command is introduced.

#### Scenario: Reader finds a command example

- **WHEN** a chapter introduces an `openspec` command
- **THEN** the chapter contains a fenced `bash` block that shows the command
- **AND** the command in the example matches the syntax of the installed CLI version documented in the chapter

### Requirement: Implementation Guided by Specifications

Chapter 5 MUST show how each implementation task maps to at least one named requirement, and MUST describe the procedure to follow when implementation reveals a specification gap.

#### Scenario: Task is mapped to a requirement

- **WHEN** Chapter 5 is checked for task-to-requirement guidance
- **THEN** it contains at least one example that names a requirement and the task that implements it

#### Scenario: Specification gap is described

- **WHEN** Chapter 5 is checked for specification-gap guidance
- **THEN** it states that the proposal, design, specification delta, and tasks must be revised before the implementation continues

### Requirement: Change Validation and Archiving

Chapter 6 MUST show the `openspec validate`, `openspec status`, and `openspec archive` commands, and MUST state that artifact validation does not prove implementation correctness.

#### Scenario: Reader validates a change

- **WHEN** a reader reaches the validation section of Chapter 6
- **THEN** the chapter shows the `openspec validate` command with the `--strict` option
- **AND** the chapter states that a successful validation does not prove that the implementation is correct

#### Scenario: Reader archives a change

- **WHEN** a reader reaches the archiving section of Chapter 6
- **THEN** the chapter shows the `openspec archive` command
- **AND** the chapter explains that the change's specification delta is applied to the main specification

### Requirement: Spec Structure

Every requirement in a specification MUST contain at least one scenario, and every scenario MUST contain a WHEN step and a THEN step.

#### Scenario: Requirement without a scenario is reported

- **WHEN** the checker script reads a requirement that has no `#### Scenario:` heading
- **THEN** the script reports the requirement by name
- **AND** the script exits with a non-zero status

#### Scenario: Scenario without a THEN step is reported

- **WHEN** the checker script reads a scenario that has a WHEN step but no THEN step
- **THEN** the script reports the scenario by name
- **AND** the script exits with a non-zero status

