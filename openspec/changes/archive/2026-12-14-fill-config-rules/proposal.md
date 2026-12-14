# Proposal: Fill In the Project Configuration

## Why

Chapter 3 teaches readers how to use `context` and `rules` in `openspec/config.yaml`, but this repository ships a configuration file that contains only commented examples. The tutorial should practice what it teaches, and the repository should give future agents guidance that they cannot infer from the code.

## What Changes

- Replace the commented example in `openspec/config.yaml` with a project `context` and per-artifact `rules` that match this tutorial.
- Add a short subsection to Chapter 3 that shows the real configuration used by this repository.

## Capabilities

### New Capabilities

None.

### Modified Capabilities

None. This change does not alter the behavior of the tutorial content specification.

## Impact

- `openspec/config.yaml`
- `docs/tutorial.md` (Chapter 3, section 3.5)
- No application code, external dependencies, or runtime behavior are affected.
