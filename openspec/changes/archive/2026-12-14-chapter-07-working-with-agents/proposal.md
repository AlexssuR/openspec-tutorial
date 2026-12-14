# Proposal: Working with AI Agents

## Why

The tutorial teaches OpenSpec manually, and Chapter 6 introduces `openspec instructions apply` for agents. Readers still lack guidance on when and how to use OpenSpec directly with an AI coding agent in day-to-day work, and where manual control is still needed.

## What Changes

- Add Chapter 7: Working with AI Agents to the tutorial.
- Describe concrete scenarios in which a developer uses OpenSpec directly with an agent, such as proposing a change, implementing tasks, and reviewing an agent's output.
- Explain which steps the developer must keep under manual control, and which checks to run before accepting agent output.
- Update the table of contents, the README, and the "What's Next" section of Chapter 6.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. The chapter is documentation only and follows the existing `tutorial-content` requirements.

## Impact

- `docs/tutorial.md` (new Chapter 7, table of contents, Chapter 6 "What's Next")
- `README.md` (chapter list and repository structure)
- No application code, external dependencies, or runtime behavior are affected.
