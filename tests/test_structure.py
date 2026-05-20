"""Validate that each skill file contains its required structural sections."""
import json
import re

import pytest


def has_heading(text: str, title: str) -> bool:
    pattern = r"^#{1,6}\s+.*" + re.escape(title) + r".*$"
    return bool(re.search(pattern, text, re.MULTILINE | re.IGNORECASE))


class TestAntigravityV1Structure:
    def test_has_core_directives(self, skills):
        assert "Core Directives" in skills["antigravity_v1"]

    def test_has_mode_a(self, skills):
        assert "Mode A" in skills["antigravity_v1"]

    def test_has_mode_b(self, skills):
        assert "Mode B" in skills["antigravity_v1"]

    def test_has_mode_c(self, skills):
        assert "Mode C" in skills["antigravity_v1"]

    def test_has_tool_hierarchy(self, skills):
        assert "Tool Hierarchy" in skills["antigravity_v1"]


class TestAntigravityV2Structure:
    def test_has_core_directives(self, skills):
        assert has_heading(skills["antigravity_v2"], "Core Directives")

    def test_has_mode_a(self, skills):
        assert "Mode A" in skills["antigravity_v2"]

    def test_has_mode_b(self, skills):
        assert "Mode B" in skills["antigravity_v2"]

    def test_has_mode_c(self, skills):
        assert "Mode C" in skills["antigravity_v2"]

    def test_has_tool_hierarchy(self, skills):
        assert has_heading(skills["antigravity_v2"], "Tool Hierarchy")

    def test_has_persistent_knowledge_section(self, skills):
        assert has_heading(skills["antigravity_v2"], "Persistent Knowledge")

    def test_has_verification_phase(self, skills):
        """v2.0 adds a Verification Phase to Mode C — ensure it's present."""
        assert "Verification Phase" in skills["antigravity_v2"]


class TestUltimateProtocolStructure:
    def test_has_zero_english_rule(self, skills):
        text = skills["ultimate"].lower()
        assert "zero-english" in text or "zero english" in text

    def test_has_execution_protocol(self, skills):
        assert has_heading(skills["ultimate"], "Execution Protocol")

    def test_has_sandbox_rule(self, skills):
        assert has_heading(skills["ultimate"], "Sandbox Rule")

    def test_json_output_block_has_required_keys(self, skills):
        """The JSON output schema block must define all four required fields."""
        match = re.search(r"```json\s*(.*?)\s*```", skills["ultimate"], re.DOTALL)
        assert match, "No JSON code block found in ultimate-protocol/SKILL.md"
        block = match.group(1)
        for key in ["status", "files_mutated", "tool_calls_made", "tests_passed"]:
            assert f'"{key}"' in block, f"JSON schema block is missing '{key}' field"

    @pytest.mark.xfail(
        reason=(
            "The JSON block uses template syntax (e.g. [list of file names], true | false) "
            "that is not valid JSON. Consider replacing with a concrete example."
        )
    )
    def test_json_output_block_is_strict_json(self, skills):
        match = re.search(r"```json\s*(.*?)\s*```", skills["ultimate"], re.DOTALL)
        assert match
        json.loads(match.group(1))
