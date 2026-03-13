---
title: "Framework Documentation Index"
type: reference
status: active
audience: all
last-updated: 2026-03-13
---

# Framework Documentation Index

**Breadcrumbs:** Docs

<!-- START doctoc generated TOC please keep comment here to allow auto update -->
<!-- DON'T EDIT THIS SECTION, INSTEAD RE-RUN doctoc TO UPDATE -->

- [Folder structure](#folder-structure)
- [Sitemap](#sitemap)
- [Documentation governance](#documentation-governance)
- [Recommended reading order](#recommended-reading-order)
- [Tooling](#tooling)

<!-- END doctoc generated TOC please keep comment here to allow auto update -->

Human-oriented index for the framework documentation kept in this repository.

## Folder structure

```text
docs/
├── README.md
└── agent_router/    <- generated router tree and governance modules
```

## Sitemap

- `docs/README.md`
- `docs/agent_router/00_AUTHORITY.md`
- `docs/agent_router/00_FALLBACK.md`
- `docs/agent_router/00_RULES_INDEX.md`
- `docs/agent_router/01_WORKFLOW/`
- `docs/agent_router/02_PRODUCT/`
- `docs/agent_router/03_SHARED/`
- `docs/agent_router/04_PROJECT/`

## Documentation governance

- `AGENTS.md` is the entry point for operational routing.
- `docs/agent_router/` is preserved as the router output tree.
- `scripts/docs/generate-router-files.py` is the router generation command.
- `scripts/docs/check_router_directionality.py` validates protected router updates.

## Recommended reading order

1. `../README.md`
2. `../AGENTS.md`
3. `agent_router/00_AUTHORITY.md`
4. `agent_router/01_WORKFLOW/DOC_UPDATES/00_entry.md`
5. `agent_router/03_SHARED/00_entry.md`

## Tooling

- `npm run docs:qa` runs Markdown lint, formatting checks, links, and frontmatter validation.
- `python -m pytest tests/doc_governance/ -q` runs the governance regression suite.
- `python scripts/docs/generate-router-files.py --check` validates router drift.
