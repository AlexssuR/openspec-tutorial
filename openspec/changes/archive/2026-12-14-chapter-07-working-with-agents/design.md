# Design: Chapter 7 — Working with AI Agents

## Context

The earlier chapters are deliberately agent-independent. Chapter 3 introduces optional AI-tool integrations, and Chapter 6 introduces `openspec instructions apply --json`. Chapter 7 connects these to realistic work, without making an agent a requirement.

## Decisions

- Organize the chapter around scenarios a developer actually meets, not around commands. Each scenario names the trigger, the OpenSpec commands involved, and the human checks.
- Scenarios:
  1. Turning a vague request into a proposal with an agent.
  2. Generating apply instructions and implementing tasks with an agent.
  3. Reviewing agent output against the specification scenarios.
  4. Handling a specification gap discovered during agent work.
  5. Archiving work an agent completed.
- Each scenario states what the agent may do and what the developer must still verify. The rule is that the agent proposes, the developer decides.
- Examples use the same change name as the tutorial's other chapters where possible, so readers can follow along.
- The chapter lists situations where agents are not a good fit, such as ambiguous requirements that have not been discussed with stakeholders.

## Trade-offs

- The chapter cannot name exact agent prompts or tool behaviors, because these change quickly. It points readers to the official setup guide instead.
