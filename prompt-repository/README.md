# Prompt Repository

Centralized, versioned, and testable repository of prompts.

## Quick Start
- Add new prompts under `categories/<use-case>/` as `.yaml` files.
- Keep metadata up to date (`id`, `version`, `status`, `tags`).
- Add sample inputs/outputs in the `examples` section.
- Register test cases under `tests/` and reference them from each prompt file.
- See `docs/` for guidelines.

## Structure
```
prompt-repository/
├─ README.md
├─ CONTRIBUTING.md
├─ CHANGELOG.md
├─ categories/
│  ├─ summarization/
│  ├─ testing/
│  ├─ compliance/
│  ├─ customer-support/
│  └─ coding/
├─ templates/
├─ tests/
└─ docs/
```

## Governance
- **Statuses**: `draft` → `in-review` → `production-ready`
- Use PRs for changes; update `CHANGELOG.md`.

