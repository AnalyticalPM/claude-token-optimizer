"""Verify that Antigravity v2.0 is a strict superset of v1 behaviors."""
import pytest

# Core behavioral keywords that must survive from v1 → v2.0.
# Each tuple is (human-readable directive name, list of keywords — any one must appear).
V1_CORE_DIRECTIVES = [
    ("no generic terminal commands", ["cat", "grep", "sed", "ls"]),
    ("chunk-based editing", ["chunk"]),
    ("stop guessing", ["guess"]),
    ("no preambles / acknowledge-and-act", ["preamble"]),
]

V1_MODES = ["Mode A", "Mode B", "Mode C"]


class TestV2SupersetsV1:
    @pytest.mark.parametrize("directive,keywords", V1_CORE_DIRECTIVES)
    def test_v2_preserves_core_directive(self, directive, keywords, skills):
        v2 = skills["antigravity_v2"].lower()
        found = any(kw.lower() in v2 for kw in keywords)
        assert found, (
            f"v2.0 appears to have dropped the v1 directive '{directive}'. "
            f"At least one of these keywords must appear: {keywords}"
        )

    @pytest.mark.parametrize("mode", V1_MODES)
    def test_v2_retains_all_v1_modes(self, mode, skills):
        assert mode in skills["antigravity_v2"], (
            f"v2.0 is missing '{mode}' which exists in v1"
        )

    def test_v2_adds_artifact_directive(self, skills):
        """v2.0 introduces artifact-first output (writing plans to .md files)."""
        v2 = skills["antigravity_v2"]
        assert ".md" in v2 and ("artifact" in v2.lower() or "local" in v2.lower()), (
            "v2.0 should document artifact-first output (writing to local .md files)"
        )

    def test_v2_adds_persistent_knowledge(self, skills):
        """v2.0 introduces Persistent Knowledge Management — must not be lost."""
        v2 = skills["antigravity_v2"]
        assert (
            "system_architecture" in v2
            or "cursorrules" in v2.lower()
            or "save state" in v2.lower()
        ), "v2.0 Persistent Knowledge Management section appears to be missing"

    def test_v2_tool_hierarchy_covers_all_four_tiers(self, skills):
        """v2.0 tool hierarchy must map to the same four conceptual tiers as v1."""
        v2 = skills["antigravity_v2"].lower()
        for tier in ["read", "edit", "create", "terminal"]:
            assert tier in v2, (
                f"v2.0 tool hierarchy appears to be missing the '{tier}' tier"
            )
