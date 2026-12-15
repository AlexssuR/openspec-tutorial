#!/usr/bin/env python3
"""Check the structure of an OpenSpec specification or change delta.

Rules checked for every requirement outside a REMOVED section:
- its description uses MUST or SHALL;
- it has at least one scenario;
- every scenario has a WHEN step and a THEN step.

Exit status: 0 when the file passes, 1 when a problem is found, 2 on usage errors.
"""

import re
import sys
from pathlib import Path

LEVEL_2 = re.compile(r"^## (.+)$")
REQUIREMENT = re.compile(r"^### Requirement: (.+)$")
SCENARIO = re.compile(r"^#### Scenario: (.+)$")
WHEN = re.compile(r"^- \*\*WHEN\*\*")
THEN = re.compile(r"^- \*\*THEN\*\*")
NORMATIVE = re.compile(r"\b(MUST|SHALL)\b")


def parse(text):
    """Return the requirements of a specification as dictionaries."""
    requirements = []
    section = ""
    requirement = None
    scenario = None

    for line in text.splitlines():
        level_2 = LEVEL_2.match(line)
        if level_2:
            section = level_2.group(1)
            requirement = None
            scenario = None
            continue

        match = REQUIREMENT.match(line)
        if match:
            requirement = {
                "name": match.group(1).strip(),
                "description": [],
                "scenarios": [],
                "removed": section.startswith("REMOVED"),
            }
            requirements.append(requirement)
            scenario = None
            continue

        if requirement is None:
            continue

        match = SCENARIO.match(line)
        if match:
            scenario = {"name": match.group(1).strip(), "when": False, "then": False}
            requirement["scenarios"].append(scenario)
            continue

        if scenario is None:
            requirement["description"].append(line)
        elif WHEN.match(line):
            scenario["when"] = True
        elif THEN.match(line):
            scenario["then"] = True

    return requirements


def check(text):
    """Return a list of human-readable problems found in the specification text."""
    requirements = [r for r in parse(text) if not r["removed"]]
    if not requirements:
        return ["no requirements found"]

    problems = []
    for requirement in requirements:
        name = requirement["name"]
        if not NORMATIVE.search("\n".join(requirement["description"])):
            problems.append(f"requirement '{name}': description must use MUST or SHALL")
        if not requirement["scenarios"]:
            problems.append(f"requirement '{name}': has no scenario")
        for scenario in requirement["scenarios"]:
            if not scenario["when"]:
                problems.append(f"scenario '{scenario['name']}' in '{name}': missing WHEN step")
            if not scenario["then"]:
                problems.append(f"scenario '{scenario['name']}' in '{name}': missing THEN step")
    return problems


def count(text):
    """Return the number of active requirements and scenarios."""
    active = [r for r in parse(text) if not r["removed"]]
    return len(active), sum(len(r["scenarios"]) for r in active)


def main(argv):
    if not argv:
        print("usage: check_spec.py SPEC_FILE [SPEC_FILE ...]", file=sys.stderr)
        return 2

    status = 0
    for name in argv:
        path = Path(name)
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as error:
            print(f"{name}: cannot read file: {error}", file=sys.stderr)
            return 2

        problems = check(text)
        if problems:
            status = 1
            for problem in problems:
                print(f"{name}: {problem}")
        else:
            requirements, scenarios = count(text)
            print(f"{name}: OK ({requirements} requirements, {scenarios} scenarios)")
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
