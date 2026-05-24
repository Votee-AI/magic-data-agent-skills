#!/usr/bin/env python3
"""
Phase 6 — Documentation consistency tests.

Validates:
- Every script referenced in SKILLS_GUIDE.md Skill Reference table exists on disk
- Every skill listed in the reference table has a SKILL.md file
- Mermaid diagram script references resolve to actual files
- EXECUTION_FRAMEWORK.md workspace file convention references exist
- Workspace templates exist and are referenced correctly
"""

import re
from pathlib import Path

import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[2]
SKILLS_DIR = PROJECT_ROOT / "skills"
DOCS_DIR = PROJECT_ROOT / "docs"
TEMPLATES_DIR = SKILLS_DIR / "magic-data-lifecycle" / "references"


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _all_skill_dirs() -> list[Path]:
    """Return skill directories that contain a SKILL.md (exclude internal underscore-prefixed dirs)."""
    return sorted(
        d for d in SKILLS_DIR.iterdir()
        if d.is_dir()
        and not d.name.startswith("_")
        and (d / "SKILL.md").exists()
    )


def _all_scripts() -> dict[str, Path]:
    """Return {script_basename: full_path} for every .py in skills/*/scripts/."""
    scripts = {}
    for skill_dir in SKILLS_DIR.iterdir():
        if skill_dir.name.startswith("_"):
            continue
        scripts_dir = skill_dir / "scripts"
        if scripts_dir.is_dir():
            for py in scripts_dir.glob("*.py"):
                scripts[py.stem] = py
    return scripts


def _extract_skill_reference_table(text: str) -> list[dict]:
    """Parse the Skill Reference table from SKILLS_GUIDE.md.

    Only parses the '## 7. Skill Reference' section which has actual script stems.
    Ignores other tables (e.g., lifecycle overview) that use descriptions instead.

    Returns list of dicts with keys: skill_name, scripts (list of stems).
    """
    entries = []
    # Only parse the Skill Reference section (has "Scripts" column header)
    ref_match = re.search(r"## 7\. Skill Reference\s*\n(.*?)(?=\n---|\n## )", text, re.DOTALL)
    if not ref_match:
        return entries
    ref_section = ref_match.group(1)
    # Match rows like: | 1 | **magic-data-loading** | detect_format, load_file, ... | ... |
    pattern = re.compile(
        r"\|\s*\d+\s*\|\s*\*\*([^*]+)\*\*\s*\|\s*([^|]+)\|"
    )
    for m in pattern.finditer(ref_section):
        skill_name = m.group(1).strip()
        scripts_str = m.group(2).strip()
        script_stems = [s.strip() for s in scripts_str.split(",") if s.strip()]
        entries.append({"skill_name": skill_name, "scripts": script_stems})
    return entries


def _extract_mermaid_script_refs(text: str) -> set[str]:
    """Extract .py script references from Mermaid diagram blocks."""
    refs = set()
    in_mermaid = False
    for line in text.splitlines():
        if "```mermaid" in line:
            in_mermaid = True
            continue
        if in_mermaid and "```" in line:
            in_mermaid = False
            continue
        if in_mermaid:
            # Match script names like load_file.py, detect_all_issues.py
            for m in re.finditer(r"(\w+)\.py", line):
                refs.add(m.group(1))
    return refs


# ---------------------------------------------------------------------------
# Tests: SKILLS_GUIDE.md
# ---------------------------------------------------------------------------

class TestSkillsGuideConsistency:
    """Validate SKILLS_GUIDE.md references match actual filesystem."""

    @pytest.fixture(autouse=True)
    def setup(self):
        self.guide_path = DOCS_DIR / "SKILLS_GUIDE.md"
        if not self.guide_path.exists():
            pytest.skip("SKILLS_GUIDE.md not present (optional doc)")
        self.text = _read_text(self.guide_path)
        self.skill_table = _extract_skill_reference_table(self.text)
        self.all_scripts = _all_scripts()

    def test_skill_reference_table_exists(self):
        """Skill Reference table should have entries."""
        assert len(self.skill_table) >= 10, (
            f"Expected >=10 skills in reference table, got {len(self.skill_table)}"
        )

    def test_each_referenced_skill_has_skill_md(self):
        """Every skill in the reference table should have a SKILL.md."""
        for entry in self.skill_table:
            skill_name = entry["skill_name"]
            skill_dir = SKILLS_DIR / skill_name
            skill_md = skill_dir / "SKILL.md"
            assert skill_md.exists(), (
                f"Skill '{skill_name}' in reference table but {skill_md} not found"
            )

    def test_each_referenced_script_exists(self):
        """Every script listed in the reference table should exist as a .py file."""
        missing = []
        for entry in self.skill_table:
            for script_stem in entry["scripts"]:
                if script_stem not in self.all_scripts:
                    missing.append(f"{entry['skill_name']}/{script_stem}.py")
        assert not missing, f"Scripts in reference table but missing on disk: {missing}"

    def test_mermaid_script_refs_exist(self):
        """Script names in Mermaid diagrams should exist as actual files."""
        refs = _extract_mermaid_script_refs(self.text)
        missing = [r for r in refs if r not in self.all_scripts]
        assert not missing, (
            f"Mermaid diagram references scripts not found on disk: {missing}"
        )

    def test_all_skills_listed_in_reference_table(self):
        """Every skill directory with SKILL.md should appear in the reference table."""
        skill_dirs = _all_skill_dirs()
        table_skill_names = {e["skill_name"] for e in self.skill_table}

        # Skills without their own scripts are not in the scripts reference table:
        # - magic-workspace-init: uses shared init script
        # - magic-data-lifecycle: orchestrator, coordinates other skills
        skip_skills = {"magic-workspace-init", "magic-data-lifecycle"}
        for skill_dir in skill_dirs:
            name = skill_dir.name
            if name in skip_skills:
                continue  # Not in script reference table by design
            assert name in table_skill_names, (
                f"Skill '{name}' has SKILL.md but is not in SKILLS_GUIDE.md reference table"
            )


# ---------------------------------------------------------------------------
# Tests: EXECUTION_FRAMEWORK.md
# ---------------------------------------------------------------------------

class TestExecutionFrameworkConsistency:
    """Validate EXECUTION_FRAMEWORK.md references."""

    @pytest.fixture(autouse=True)
    def setup(self):
        self.exec_path = DOCS_DIR / "EXECUTION_FRAMEWORK.md"
        if not self.exec_path.exists():
            pytest.skip("EXECUTION_FRAMEWORK.md not present (optional doc)")
        self.text = _read_text(self.exec_path)

    def test_workspace_file_convention_section_exists(self):
        """Should have a Workspace File Convention section."""
        assert "Workspace File Convention" in self.text

    def test_workspace_state_md_mentioned(self):
        """workspace_state.md should be documented."""
        assert "workspace_state.md" in self.text

    def test_analysis_journal_md_mentioned(self):
        """analysis_journal.md should be documented."""
        assert "analysis_journal.md" in self.text

    def test_skill_md_convention_section_exists(self):
        """Should have a SKILL.md Convention section."""
        assert "SKILL.md" in self.text


# ---------------------------------------------------------------------------
# Tests: Workspace templates
# ---------------------------------------------------------------------------

class TestWorkspaceTemplatesExist:
    """Validate workspace templates exist on disk."""

    def test_workspace_state_template_exists(self):
        path = TEMPLATES_DIR / "workspace_state_template.md"
        assert path.exists(), f"Missing: {path}"

    def test_analysis_journal_template_exists(self):
        path = TEMPLATES_DIR / "analysis_journal_template.md"
        assert path.exists(), f"Missing: {path}"

    def test_workspace_state_template_has_required_sections(self):
        """workspace_state.md template should have key section headers."""
        path = TEMPLATES_DIR / "workspace_state_template.md"
        text = _read_text(path)
        required = ["Objective", "Data Overview", "Current Plan",
                     "Current Task", "Completed Work"]
        for section in required:
            assert section in text, (
                f"workspace_state_template.md missing section: {section}"
            )

    def test_analysis_journal_template_has_required_sections(self):
        """analysis_journal.md template should have key section headers."""
        path = TEMPLATES_DIR / "analysis_journal_template.md"
        text = _read_text(path)
        required = ["Summary", "Decisions", "Open Questions"]
        for section in required:
            assert section in text, (
                f"analysis_journal_template.md missing section: {section}"
            )


# ---------------------------------------------------------------------------
# Tests: Architecture description
# ---------------------------------------------------------------------------

class TestArchitectureDocumentation:
    """Validate architecture documentation in SKILLS_GUIDE.md."""

    @pytest.fixture(autouse=True)
    def setup(self):
        path = DOCS_DIR / "SKILLS_GUIDE.md"
        if not path.exists():
            pytest.skip("SKILLS_GUIDE.md not present (optional doc)")
        self.text = _read_text(path)

    def test_two_layer_architecture_documented(self):
        """SKILLS_GUIDE.md should explain the SKILL.md vs SKILLS_GUIDE.md distinction."""
        assert "SKILL.md" in self.text
        # Should mention agents read SKILL.md
        assert "agent" in self.text.lower()

    def test_mermaid_diagrams_present(self):
        """Should have at least 4 Mermaid diagrams."""
        count = self.text.count("```mermaid")
        assert count >= 4, f"Expected >=4 Mermaid diagrams, found {count}"

    def test_workspace_memory_section_present(self):
        """Should have Workspace Memory Files section."""
        assert "Workspace Memory Files" in self.text

    def test_resuming_section_present(self):
        """Should have resume/interrupted work section."""
        assert "Resuming" in self.text or "Resume" in self.text
