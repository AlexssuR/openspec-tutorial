# Design: Project Configuration

## Context

The repository is documentation only. Agents that create or update changes need to know three things that are not visible from the files alone:

- Every chapter is a Git tag milestone, and existing tags must not be moved.
- Chapters are written in Markdown and must stay consistent with the tutorial's numbering and naming conventions.
- Changes that only touch documentation skip specification deltas.

## Decisions

- **Context** holds only these project-level constraints, not a general description of the repository. The README already describes the project, so the context does not repeat it.
- **Rules** are added for `proposal`, `design`, and `tasks` only. These are the artifacts where missing guidance most often causes rework.
- Rules are phrased as short, checkable statements so that a reviewer can tell whether they were followed.

## Trade-offs

- Rules that are too strict slow down changes. The chosen rules are limited to conventions this repository actually depends on.
