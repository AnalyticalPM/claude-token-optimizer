"""Check that files and paths referenced within the repo actually exist."""
import re
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).parent.parent


class TestInternalFileReferences:
    @pytest.mark.xfail(
        reason=(
            "README.md line 43 references BENCHMARK.md ('See BENCHMARK.md for the raw logs') "
            "but that file does not exist. Create it with the 5-task stress-test logs."
        )
    )
    def test_benchmark_md_exists(self):
        assert (REPO_ROOT / "BENCHMARK.md").exists()

    def test_all_skill_files_exist(self):
        for rel in [
            "antigravity/SKILL.md",
            "antigravity2.0/SKILL.md",
            "ultimate-protocol/SKILL.md",
        ]:
            assert (REPO_ROOT / rel).exists(), f"Expected skill file not found: {rel}"

    def test_all_skill_dirs_exist(self):
        for d in ["antigravity", "antigravity2.0", "ultimate-protocol"]:
            assert (REPO_ROOT / d).is_dir(), f"Expected skill directory not found: {d}"

    def test_readme_local_image_paths_exist(self):
        """Any relative image paths in README.md must resolve on disk."""
        readme = (REPO_ROOT / "README.md").read_text()
        # Only match relative paths — skip http(s) URLs
        local_images = re.findall(r"!\[.*?\]\((?!https?://)([^)]+)\)", readme)
        for img_path in local_images:
            full = REPO_ROOT / img_path.strip()
            assert full.exists(), f"README references a local image that doesn't exist: {img_path}"
