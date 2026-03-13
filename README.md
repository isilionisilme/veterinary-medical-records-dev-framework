# Development Framework

This repository is the framework layer extracted from the original monorepo. It keeps the AI-agent routing system, documentation governance rules, and docs automation tooling, without the application-specific backend, frontend, Docker stack, or product documentation.

## What It Contains

- `AGENTS.md` as the operational entry point for coding agents.
- `docs/agent_router/` with the router, workflow modules, and generated mini-files.
- `scripts/docs/` with governance guards, router generation, parity checks, and link checks.
- `scripts/ci/` with the preserved hook and branch-validation utilities.
- `scripts/quality/validate-frontmatter.py` for Markdown metadata validation.
- `tests/doc_governance/` with the surviving Python test suite for doc-governance behavior.

## Typical Use

Use this repo as a reusable framework for documentation-heavy development workflows:

- route agent behavior through `AGENTS.md` and `docs/agent_router/`
- validate router drift with `python scripts/docs/generate-router-files.py --check`
- run governance checks in CI via `.github/workflows/doc-governance.yml`
- lint and format documentation with the npm scripts in `package.json`

## Quickstart

Python:

```bash
python -m pip install --upgrade pip
pip install pytest pyyaml
python -m pytest tests/doc_governance/ -x --tb=short -q
python scripts/docs/check_router_directionality.py --base-ref origin/main
```

Node.js tooling:

```bash
npm install
npm run docs:qa
```

## Repository Layout

- `docs/README.md` documents the framework documentation surface.
- `docs/agent_router/` is preserved as the generated router tree.
- `scripts/docs/` contains the authoritative guard and generation scripts.
- `.github/prompts/` contains the operational runbooks referenced by `AGENTS.md`.

## Maintenance Notes

- Router files marked `AUTO-GENERATED` must be updated through their canonical source plus `python scripts/docs/generate-router-files.py`.
- The framework intentionally excludes any product-specific application code.
- The preserved CI helpers are `scripts/ci/install-pre-commit-hook.ps1`, `scripts/ci/install-pre-push-hook.ps1`, and `scripts/ci/validate-branch-name.ps1`.
- No commit or push is performed automatically as part of cleanup tasks.
