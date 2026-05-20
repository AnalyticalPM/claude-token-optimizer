"""Shared fixtures and helpers for the skill test suite."""
from pathlib import Path

import pytest
import yaml

REPO_ROOT = Path(__file__).parent.parent

SKILL_PATHS = {
    "antigravity_v1": REPO_ROOT / "antigravity" / "SKILL.md",
    "antigravity_v2": REPO_ROOT / "antigravity2.0" / "SKILL.md",
    "ultimate": REPO_ROOT / "ultimate-protocol" / "SKILL.md",
}


def parse_frontmatter(path: Path):
    """Return (frontmatter_dict | None, body_text)."""
    text = path.read_text()
    if text.startswith("---"):
        parts = text.split("---", 2)
        if len(parts) >= 3:
            try:
                fm = yaml.safe_load(parts[1])
                return fm, parts[2]
            except yaml.YAMLError:
                return None, text
    return None, text


@pytest.fixture(scope="session")
def skills():
    return {k: v.read_text() for k, v in SKILL_PATHS.items()}


@pytest.fixture(scope="session")
def skill_frontmatter():
    return {k: parse_frontmatter(v) for k, v in SKILL_PATHS.items()}
