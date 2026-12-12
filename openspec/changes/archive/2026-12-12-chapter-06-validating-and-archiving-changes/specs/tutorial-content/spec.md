# Spec Delta

## ADDED Requirements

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