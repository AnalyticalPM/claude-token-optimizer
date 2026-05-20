"""Validate Ultimate Protocol correctness and cross-project portability."""
import re

import pytest


class TestPortability:
    def test_sandbox_rule_has_no_hardcoded_flutter_commands(self, skills):
        """
        The Sandbox Rule must not hardcode Flutter-specific commands.
        Using `flutter analyze` / `flutter test` breaks the protocol for every
        non-Flutter project. Generic placeholders (e.g. <test-command>) should
        be used instead.
        """
        flutter_refs = re.findall(r"`flutter\s+\w+`", skills["ultimate"])
        assert not flutter_refs, (
            f"ultimate-protocol/SKILL.md hardcodes Flutter commands: {flutter_refs}. "
            "Replace them with a generic placeholder so the protocol works for any stack."
        )

    def test_no_other_framework_commands_hardcoded(self, skills):
        """No other framework-specific CLI tools should be hardcoded without context."""
        framework_patterns = [
            r"`rails\s+\w+`",
            r"`mvn\s+\w+`",
            r"`cargo\s+\w+`",
        ]
        for pattern in framework_patterns:
            refs = re.findall(pattern, skills["ultimate"])
            assert not refs, (
                f"ultimate-protocol/SKILL.md hardcodes framework-specific commands: {refs}"
            )


class TestCompleteness:
    def test_zero_english_rule_uses_absolute_prohibition(self, skills):
        prohibitions = ["never", "forbidden", "prohibited", "strictly", "must not"]
        assert any(w in skills["ultimate"].lower() for w in prohibitions), (
            "The Zero-English rule should contain an explicit absolute prohibition keyword"
        )

    def test_specifies_failure_handling(self, skills):
        """Protocol must say what to do when sandbox verification fails."""
        text = skills["ultimate"].lower()
        assert any(kw in text for kw in ["fail", "fix", "retry", "error"]), (
            "Ultimate Protocol should state what to do when sandbox verification fails"
        )

    def test_status_enum_documents_both_outcomes(self, skills):
        """JSON status field must document both the success and failure states."""
        assert "success" in skills["ultimate"] and "failed" in skills["ultimate"], (
            "JSON status schema should document both success and failure values"
        )

    def test_json_output_block_has_all_required_fields(self, skills):
        match = re.search(r"```json\s*(.*?)\s*```", skills["ultimate"], re.DOTALL)
        assert match, "No JSON code block found in ultimate-protocol/SKILL.md"
        block = match.group(1)
        for field in ["status", "files_mutated", "tool_calls_made", "tests_passed"]:
            assert f'"{field}"' in block, f"JSON output block is missing '{field}'"
