from __future__ import annotations

import re
from pathlib import Path

import yaml

REPO_ROOT = Path(__file__).resolve().parents[2]
ROOT_AGENTS = REPO_ROOT / "AGENTS.md"
DOC_GOVERNANCE_WORKFLOW = REPO_ROOT / ".github" / "workflows" / "doc-governance.yml"
RULES_INDEX = REPO_ROOT / "docs" / "agent_router" / "00_RULES_INDEX.md"
DOC_UPDATES_ENTRY = (
    REPO_ROOT / "docs" / "agent_router" / "01_WORKFLOW" / "DOC_UPDATES" / "00_entry.md"
)
DOC_UPDATES_NORMALIZE = (
    REPO_ROOT / "docs" / "agent_router" / "01_WORKFLOW" / "DOC_UPDATES" / "20_normalize_rules.md"
)
DOC_UPDATES_CHECKLIST = (
    REPO_ROOT / "docs" / "agent_router" / "01_WORKFLOW" / "DOC_UPDATES" / "30_checklist.md"
)
DOC_UPDATES_TEST_IMPACT_MAP = (
    REPO_ROOT / "docs" / "agent_router" / "01_WORKFLOW" / "DOC_UPDATES" / "test_impact_map.json"
)
DOC_UPDATES_ROUTER_PARITY_MAP = (
    REPO_ROOT / "docs" / "agent_router" / "01_WORKFLOW" / "DOC_UPDATES" / "router_parity_map.json"
)
DOC_TEST_SYNC_GUARD = REPO_ROOT / "scripts" / "docs" / "check_doc_test_sync.py"
DOC_ROUTER_PARITY_GUARD = REPO_ROOT / "scripts" / "docs" / "check_doc_router_parity.py"
PRECOMMIT_INSTALLER = REPO_ROOT / "scripts" / "ci" / "install-pre-commit-hook.ps1"
DOCS_ROOT = REPO_ROOT / "docs"
FRONTMATTER_PATTERN = re.compile(r"\A---\n(?P<frontmatter>.*?)\n---\n", re.DOTALL)
GITHUB_PROMPTS_DIR = REPO_ROOT / ".github" / "prompts"
GITHUB_INSTRUCTIONS_DIR = REPO_ROOT / ".github" / "instructions"


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _load_frontmatter(path: Path) -> dict[str, object]:
    text = _read_text(path)
    match = FRONTMATTER_PATTERN.match(text)
    assert match, f"Missing YAML frontmatter: {path.relative_to(REPO_ROOT)}"
    data = yaml.safe_load(match.group("frontmatter"))
    assert isinstance(data, dict), f"Frontmatter must be a mapping: {path.relative_to(REPO_ROOT)}"
    return data


def test_doc_updates_core_files_exist() -> None:
    assert ROOT_AGENTS.exists(), "Missing AGENTS.md router entrypoint."
    assert DOC_GOVERNANCE_WORKFLOW.exists(), "Missing doc-governance workflow."
    assert DOC_UPDATES_ENTRY.exists(), "Missing DOC_UPDATES entry module."
    assert DOC_UPDATES_NORMALIZE.exists(), "Missing DOC_UPDATES normalization module."
    assert DOC_UPDATES_CHECKLIST.exists(), "Missing DOC_UPDATES checklist module."
    assert DOC_UPDATES_TEST_IMPACT_MAP.exists(), "Missing DOC_UPDATES test impact map."
    assert DOC_UPDATES_ROUTER_PARITY_MAP.exists(), "Missing DOC_UPDATES router parity map."
    assert DOC_TEST_SYNC_GUARD.exists(), "Missing doc/test sync guard script."
    assert DOC_ROUTER_PARITY_GUARD.exists(), "Missing doc/router parity guard script."
    assert PRECOMMIT_INSTALLER.exists(), "Missing pre-commit hook installer."
    assert RULES_INDEX.exists(), "Missing rules index."


def test_github_operational_prompts_exist() -> None:
    expected_files = {
        "code-review.prompt.md",
        "doc-updates.prompt.md",
        "pr-workflow.prompt.md",
        "scope-boundary.prompt.md",
        "start-work.prompt.md",
    }

    actual_files = {path.name for path in GITHUB_PROMPTS_DIR.glob("*.prompt.md")}

    assert actual_files == expected_files


def test_github_instructions_exist() -> None:
    expected_files: set[str] = set()
    actual_files = {path.name for path in GITHUB_INSTRUCTIONS_DIR.glob("*.instructions.md")}
    assert actual_files == expected_files


def test_instructions_files_have_valid_applyto_patterns() -> None:
    for instructions_file in sorted(GITHUB_INSTRUCTIONS_DIR.glob("*.instructions.md")):
        frontmatter = _load_frontmatter(instructions_file)
        apply_to = frontmatter.get("applyTo")
        assert isinstance(apply_to, str) and apply_to.strip(), (
            f"Missing applyTo in {instructions_file.relative_to(REPO_ROOT)}"
        )

        matches = {
            path.relative_to(REPO_ROOT).as_posix()
            for path in REPO_ROOT.glob(apply_to)
            if path.is_file()
        }
        assert matches, (
            f"applyTo pattern {apply_to!r} in {instructions_file.relative_to(REPO_ROOT)} "
            "does not match any file"
        )


def test_docs_top_level_folders_are_framework_only() -> None:
    actual_dirs = {
        child.name
        for child in DOCS_ROOT.iterdir()
        if child.is_dir() and not child.name.startswith(".")
    }
    assert actual_dirs == {"agent_router"}


def test_agents_routes_docs_updated_intent_to_doc_updates() -> None:
    text = _read_text(ROOT_AGENTS)
    lower = text.lower()
    assert "docs/agent_router/01_WORKFLOW/DOC_UPDATES/00_entry.md" in text
    assert "documentation was updated" in lower
    assert "run the doc_updates normalization pass once" in lower


def test_doc_updates_entry_covers_triggers_and_summary_schema() -> None:
    text = _read_text(DOC_UPDATES_ENTRY)
    lower = text.lower()
    assert "A: user specifies document(s)" in text
    assert "B: user does not specify docs" in text
    assert "C: user asks to update a legacy/reference doc" in text
    assert "Use case D" in text
    assert "Use case E" in text
    assert "git status --porcelain" in text
    assert "git diff --name-status" in text
    assert "git diff --cached --name-status" in text
    assert "@{upstream}..HEAD" in text
    assert "<base_ref>...HEAD" in text
    assert "git diff -- <path>" in text
    assert "test_impact_map.json" in text
    assert "router_parity_map.json" in text
    assert "Related tests/guards updated" in text
    assert "Evidence source" in text
    assert "Source→Router parity" in text
    assert "DOC_UPDATES Summary" in text
    assert "Propagation gaps" in text
    assert "show me the unpropagated changes" in lower
    assert "muestrame los cambios no propagados" in lower


def test_checklist_enforces_discovery_and_anti_loop() -> None:
    text = _read_text(DOC_UPDATES_CHECKLIST)
    assert "git status --porcelain" in text
    assert "git diff --name-status" in text
    assert "@{upstream}..HEAD" in text
    assert "<base_ref>...HEAD" in text
    assert "Normaliz" in text and "no loop" in text.lower()
    assert "DOC_UPDATES Summary" in text
    assert "Propagation gaps" in text
    assert "related test/guard file was updated" in text
    assert "router_parity_map.json" in text
    assert "Source-to-router parity status" in text
    assert "Evidence source per processed doc" in text


def test_doc_governance_workflow_uses_new_test_path_and_lightweight_deps() -> None:
    text = _read_text(DOC_GOVERNANCE_WORKFLOW)
    assert "pytest tests/doc_governance/" in text
    assert "pip install pytest pyyaml" in text
    assert "requirements-dev.txt" not in text


def test_doc_updates_maps_remain_fail_closed() -> None:
    impact_map = _read_text(DOC_UPDATES_TEST_IMPACT_MAP)
    parity_map = _read_text(DOC_UPDATES_ROUTER_PARITY_MAP)
    assert '"fail_on_unmapped_docs": true' in impact_map
    assert '"docs/agent_router/*.md"' in impact_map
    assert '"docs/agent_router/**/*.md"' in impact_map
    assert '"owner_any"' in impact_map
    assert '"fail_on_unmapped_sources": true' in parity_map
    assert '"required_source_globs"' in parity_map