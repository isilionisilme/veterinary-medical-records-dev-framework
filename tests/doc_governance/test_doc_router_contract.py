from __future__ import annotations

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
ROUTER_ROOT = REPO_ROOT / "docs" / "agent_router"
ROOT_AGENTS = REPO_ROOT / "AGENTS.md"
AUTHORITY_DOC = ROUTER_ROOT / "00_AUTHORITY.md"
FALLBACK_DOC = ROUTER_ROOT / "00_FALLBACK.md"
RULES_INDEX_DOC = ROUTER_ROOT / "00_RULES_INDEX.md"
DOC_GOVERNANCE_WORKFLOW = REPO_ROOT / ".github" / "workflows" / "doc-governance.yml"

DOC_REF_PATTERN = re.compile(r"(docs/[A-Za-z0-9_./-]+\.md)")

MAX_AUTHORITY_CHARS = 3000
MAX_AGENTS_NON_EMPTY_LINES = 30


def _read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _extract_doc_refs(text: str) -> set[str]:
    return set(DOC_REF_PATTERN.findall(text))


def test_entrypoint_contract_paths_exist() -> None:
    assert ROOT_AGENTS.exists(), "Missing root AGENTS.md entrypoint."
    assert AUTHORITY_DOC.exists(), "Missing authority router document."
    assert FALLBACK_DOC.exists(), "Missing fallback router document."
    assert RULES_INDEX_DOC.exists(), "Missing rules index document."
    assert DOC_GOVERNANCE_WORKFLOW.exists(), "Missing doc-governance workflow."

    agents_text = _read_text(ROOT_AGENTS)
    assert ".github/prompts/start-work.prompt.md" in agents_text
    assert ".github/prompts/pr-workflow.prompt.md" in agents_text
    assert ".github/prompts/code-review.prompt.md" in agents_text
    assert ".github/prompts/doc-updates.prompt.md" in agents_text
    assert ".github/prompts/scope-boundary.prompt.md" in agents_text
    assert "docs/agent_router/00_AUTHORITY.md" in agents_text
    assert "docs/agent_router/00_FALLBACK.md" in agents_text


def test_agents_entrypoint_uses_runbooks_and_stays_small() -> None:
    agents_text = _read_text(ROOT_AGENTS)
    non_empty_lines = [line for line in agents_text.splitlines() if line.strip()]

    assert "Start with the matching operational runbook" in agents_text
    assert len(non_empty_lines) <= MAX_AGENTS_NON_EMPTY_LINES


def test_authority_doc_stays_small() -> None:
    assert len(_read_text(AUTHORITY_DOC)) <= MAX_AUTHORITY_CHARS


def test_rules_index_router_owner_references_resolve() -> None:
    missing_refs: list[str] = []

    for ref in _extract_doc_refs(_read_text(RULES_INDEX_DOC)):
        if ref.startswith("docs/agent_router/") and not (REPO_ROOT / ref).exists():
            missing_refs.append(ref)

    assert not missing_refs, "Rules index router references missing files:\n" + "\n".join(missing_refs)


def test_router_docs_do_not_use_legacy_top_level_paths() -> None:
    forbidden_paths = (
        "docs/00_AUTHORITY.md",
        "docs/00_FALLBACK.md",
        "docs/00_RULES_INDEX.md",
        "docs/01_WORKFLOW/",
        "docs/02_PRODUCT/",
        "docs/03_SHARED/",
        "docs/04_PROJECT/",
    )
    violations: list[str] = []

    for markdown_file in ROUTER_ROOT.rglob("*.md"):
        text = _read_text(markdown_file)
        for forbidden in forbidden_paths:
            if forbidden in text:
                violations.append(f"{markdown_file}: {forbidden}")

    assert not violations, "Found legacy paths in router docs:\n" + "\n".join(violations)


def test_operational_modules_do_not_directly_load_human_docs() -> None:
    forbidden_prefixes = ("docs/shared/", "docs/projects/")
    violations: list[str] = []

    for subfolder in ("01_WORKFLOW", "02_PRODUCT"):
        folder = ROUTER_ROOT / subfolder
        for markdown_file in folder.rglob("*.md"):
            for ref in _extract_doc_refs(_read_text(markdown_file)):
                if ref.startswith(forbidden_prefixes):
                    violations.append(f"{markdown_file}: {ref}")

    assert not violations, (
        "Operational modules should route through docs/agent_router/*, "
        "not direct human docs:\n" + "\n".join(violations)
    )