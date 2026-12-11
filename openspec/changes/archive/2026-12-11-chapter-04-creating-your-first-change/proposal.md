# Proposal: Creating Your First Change

## Why

Readers understand how OpenSpec is installed and initialized, but have not yet created a change. They need a practical introduction to the change workflow and the artifacts used to describe, plan, and organize proposed work.

## What Changes

- Add Chapter 4 to the tutorial.
- Explain what an OpenSpec change is and how its directory is organized.
- Demonstrate creating a change with the OpenSpec CLI.
- Explain the purpose and structure of the proposal, specification, design, and tasks artifacts.
- Introduce requirements, scenarios, normative language, and specification delta operations.
- Guide readers through creating and reviewing a complete change.

## Capabilities

### New Capabilities

- `tutorial-content`: Defines the organization and learning expectations of the tutorial.

### Modified Capabilities

None.

## Impact

- `docs/tutorial.md`: Add Chapter 4.
- `openspec/changes/chapter-04-working-with-specifications/`: Store the planning artifacts and specification delta.
- `openspec/specs/tutorial-content/`: Receive the resulting main specification when the change is archived.