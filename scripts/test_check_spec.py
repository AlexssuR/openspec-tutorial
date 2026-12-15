"""Tests for check_spec.py. Run with: python3 -m unittest discover scripts"""

import unittest
from pathlib import Path

from check_spec import check

REPO_ROOT = Path(__file__).resolve().parent.parent

VALID = """# Example Specification

## Purpose

Example.

## Requirements

### Requirement: Greeting

The system MUST greet the user.

#### Scenario: User opens the app

- **WHEN** the user opens the app
- **THEN** a greeting is shown
"""


class CheckSpecTests(unittest.TestCase):
    def test_valid_specification_has_no_problems(self):
        self.assertEqual(check(VALID), [])

    def test_requirement_without_scenario_is_reported(self):
        text = VALID.replace("#### Scenario: User opens the app", "#### Note")
        problems = check(text)
        self.assertIn("requirement 'Greeting': has no scenario", problems)

    def test_scenario_without_then_step_is_reported(self):
        text = VALID.replace("- **THEN** a greeting is shown\n", "")
        problems = check(text)
        self.assertEqual(
            problems,
            ["scenario 'User opens the app' in 'Greeting': missing THEN step"],
        )

    def test_description_without_normative_keyword_is_reported(self):
        text = VALID.replace("The system MUST greet the user.", "The system greets the user.")
        problems = check(text)
        self.assertEqual(problems, ["requirement 'Greeting': description must use MUST or SHALL"])

    def test_removed_requirement_is_not_checked(self):
        text = VALID + "\n## REMOVED Requirements\n\n### Requirement: Old Feature\n\nNo scenarios.\n"
        self.assertEqual(check(text), [])

    def test_tutorial_content_specification_passes(self):
        spec = REPO_ROOT / "openspec" / "specs" / "tutorial-content" / "spec.md"
        self.assertEqual(check(spec.read_text(encoding="utf-8")), [])


if __name__ == "__main__":
    unittest.main()
