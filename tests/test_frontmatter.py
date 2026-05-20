"""Validate YAML front matter in every skill file."""
import pytest

SKILLS_WITH_FRONTMATTER = ["antigravity_v1", "antigravity_v2", "ultimate"]


class TestFrontmatterPresence:
    @pytest.mark.parametrize("skill", SKILLS_WITH_FRONTMATTER)
    def test_has_frontmatter(self, skill, skill_frontmatter):
        fm, _ = skill_frontmatter[skill]
        assert fm is not None, (
            f"{skill}/SKILL.md is missing YAML front matter. "
            "Add a --- delimited block at the top of the file."
        )


class TestRequiredFields:
    @pytest.mark.parametrize("skill", SKILLS_WITH_FRONTMATTER)
    def test_name_present_and_nonempty(self, skill, skill_frontmatter):
        fm, _ = skill_frontmatter[skill]
        assert fm is not None
        assert isinstance(fm.get("name"), str) and fm["name"].strip(), (
            f"{skill}: front matter 'name' must be a non-empty string"
        )

    @pytest.mark.parametrize("skill", SKILLS_WITH_FRONTMATTER)
    def test_description_present_and_nonempty(self, skill, skill_frontmatter):
        fm, _ = skill_frontmatter[skill]
        assert fm is not None
        assert isinstance(fm.get("description"), str) and fm["description"].strip(), (
            f"{skill}: front matter 'description' must be a non-empty string"
        )

    @pytest.mark.parametrize("skill", SKILLS_WITH_FRONTMATTER)
    def test_name_has_no_spaces(self, skill, skill_frontmatter):
        """Skill names are used as slash-command identifiers; spaces break activation."""
        fm, _ = skill_frontmatter[skill]
        assert fm is not None
        name = fm.get("name", "")
        assert " " not in name, (
            f"{skill}: 'name' field contains spaces: '{name}'. Use hyphens instead."
        )
