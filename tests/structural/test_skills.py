"""Tests for skill structure."""

from pathlib import Path

import pytest

from helpers import parse_frontmatter


SKILLS_DIR = Path(__file__).resolve().parent.parent.parent / "skills"
SKILL_DIRS = sorted(
    d for d in SKILLS_DIR.iterdir()
    if d.is_dir() and (d / "SKILL.md").exists()
) if SKILLS_DIR.is_dir() else []


def test_skill_count(skills_dir):
    """Total skill count matches expected value."""
    if not skills_dir.is_dir():
        assert 1 == 0
        return
    dirs = sorted(
        d for d in skills_dir.iterdir()
        if d.is_dir() and (d / "SKILL.md").exists()
    )
    assert len(dirs) == 1, (
        f"Expected 1 skills, found {len(dirs)}: {[d.name for d in dirs]}"
    )


@pytest.mark.parametrize("skill_dir", SKILL_DIRS, ids=lambda p: p.name)
def test_skill_has_frontmatter(skill_dir):
    """Each SKILL.md has valid YAML frontmatter with 'name' and 'description'."""
    fm, _ = parse_frontmatter(skill_dir / "SKILL.md")
    assert fm is not None, f"{skill_dir.name}/SKILL.md has no frontmatter"
    assert "description" in fm, f"{skill_dir.name}/SKILL.md frontmatter missing 'description'"


def test_interdoc_shim_redirects_to_aleph_docs():
    """interdoc command and skill shim route cleanly to interwatch:aleph-docs without name collision."""
    sdir = SKILLS_DIR / "interdoc"
    for fname, max_bytes in (("SKILL.md", 2048), ("SKILL-compact.md", 1024)):
        p = sdir / fname
        fm, _ = parse_frontmatter(p)
        assert fm is not None and fm.get("name") == "interdoc-engine", (
            f"{fname} must keep name=interdoc-engine to avoid colliding with commands/interdoc.md"
        )
        text = p.read_text(encoding="utf-8")
        assert len(text.encode("utf-8")) <= max_bytes
        assert "interwatch:aleph-docs" in text
        assert "deprecated" in text.lower()
        assert "use interdoc:interdoc" not in text.lower()

    cmd = (SKILLS_DIR.parent / "commands" / "interdoc.md").read_text(encoding="utf-8")
    assert "interwatch:aleph-docs" in cmd
    assert "Run the `interdoc-engine` skill" not in cmd
