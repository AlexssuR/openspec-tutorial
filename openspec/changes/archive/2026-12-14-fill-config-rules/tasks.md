# Tasks

## 1. Update the Project Configuration

- [ ] 1.1 Replace the commented example in `openspec/config.yaml` with the project `context`.
- [ ] 1.2 Add `rules` for the `proposal`, `design`, and `tasks` artifacts.
- [ ] 1.3 Check that `openspec status` still reads the configuration without errors.

## 2. Document the Configuration

- [ ] 2.1 Add a subsection to Chapter 3 that shows the repository's real configuration.
- [ ] 2.2 Explain how each rule affects the artifacts created for future changes.

## 3. Verify

- [ ] 3.1 Run `openspec validate --all --strict` and confirm that it passes.
- [ ] 3.2 Confirm that the examples in Chapter 3 match `openspec/config.yaml`.
