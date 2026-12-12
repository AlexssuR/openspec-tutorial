# tutorial-content Specification

## Purpose

Defines the organization and practical learning expectations of the OpenSpec tutorial.

## Requirements

### Requirement: Chapter Organization

Each completed tutorial chapter MUST have a clear title, an introduction, and logically organized sections.

#### Scenario: Reader opens a completed chapter

- **WHEN** a reader opens a completed tutorial chapter
- **THEN** the chapter presents its subject clearly
- **AND** its sections follow a logical learning sequence

### Requirement: Practical Learning Examples

The tutorial MUST include practical examples for the OpenSpec concepts it teaches.

#### Scenario: Reader learns an OpenSpec workflow

- **WHEN** a chapter introduces an OpenSpec concept or workflow
- **THEN** the chapter provides a relevant practical example
- **AND** the example is consistent with the documented OpenSpec behavior

### Requirement: Implementation Guided by Specifications

The tutorial MUST explain how to use approved specification requirements and scenarios to guide implementation tasks and verify the completed work.

#### Scenario: Translating requirements into implementation tasks

- **WHEN** a reader begins implementing an approved change
- **THEN** the reader can identify which specification requirements the tasks address
- **AND** the implementation tasks provide a practical path toward satisfying those requirements

#### Scenario: Verifying an implementation against the specification

- **WHEN** a reader completes an implementation task
- **THEN** the reader can check the result against the relevant specification scenarios
- **AND** identify any requirement that remains unsatisfied

#### Scenario: Implementation reveals a specification gap

- **WHEN** implementation reveals that an approved requirement is incomplete or incorrect
- **THEN** the tutorial explains that the change must be reviewed and its planning artifacts updated
- **AND** the implementation must not silently diverge from the approved specification

### Requirement: Change Validation and Archiving

The tutorial MUST explain how to review and validate a completed OpenSpec change, archive it, and confirm that its specification delta has been incorporated into the accepted main specification.

#### Scenario: Reviewing a completed change

- **WHEN** a reader finishes implementing an OpenSpec change
- **THEN** the reader can review the planning artifacts and completed tasks
- **AND** verify the implementation against the relevant specification requirements and scenarios before archiving

#### Scenario: Validating change artifacts

- **WHEN** a reader is ready to close a change
- **THEN** the reader can use OpenSpec validation commands to check the change artifacts
- **AND** understand that artifact validation does not independently prove implementation correctness

#### Scenario: Archiving a completed change

- **WHEN** a reader archives a completed change
- **THEN** the tutorial explains that the change's specification delta is applied to the accepted main specification
- **AND** the change is moved into the archive

#### Scenario: Confirming the archive

- **WHEN** a reader finishes archiving a change
- **THEN** the reader can confirm that the change appears in the archived changes list
- **AND** inspect the main specification to confirm that the accepted requirements are present
