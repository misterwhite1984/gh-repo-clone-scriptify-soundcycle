# GitHub Copilot instructions for gh-repo-clone-scriptify-soundcycle ✅

## Snapshot (what I found)
- Repository: `gh-repo-clone-scriptify-soundcycle` (owner: `misterwhite1984`) 
- Branch: `main` (default/current)
- Current contents: minimal Python scaffold added: `src/soundcycle/` (package), `tests/` (pytest tests), `pyproject.toml`, `requirements.txt`, `LICENSE`, and `.github/workflows/ci.yml`

---

## Scaffold added — Python ⚙️
- A small Python package `soundcycle` now lives in `src/` with a simple CLI (`python -m soundcycle.cli`).
- Tests use `pytest` and live in `tests/` (`pytest` runs the tests).
- CI runs `pytest` on Python 3.10–3.12 in `.github/workflows/ci.yml`.
- Use `pip install -r requirements.txt` inside a virtualenv to install test deps.

---

---

## High-level intent for an AI coding agent 💡
- Do not assume a language, framework, or architecture. Ask clarifying questions before introducing new technologies or external services.
- Prioritize small, incremental work: create a minimal scaffold, add tests, and update `README.md` with usage and build steps.
- Make changes transparent: each PR should include a clear description and rationale, and add or update tests demonstrating the behavior.

---

## Concrete, discoverable tasks (safe defaults) 🔧
- If the maintainer has not specified a language, propose 2 options (e.g., a small Python or Node.js scaffold) with pros/cons and wait for confirmation before proceeding.
- When adding code, follow this minimal layout: 
  - `src/` — implementation
  - `tests/` — unit/integration tests
  - `README.md` — usage, install, and test commands
  - `LICENSE` — ask the maintainer which license to apply
- If adding CI, create a simple GitHub Actions workflow at `.github/workflows/ci.yml` that runs the project's tests (keep runs lightweight).

---

## PR & commit guidance (what maintainers expect) ✍️
- Keep each PR focused and small (one logical change per PR).
- Use descriptive commit messages, e.g., `feat: add basic Python scaffold` or `test: add unit tests for X`.
- Include a short testing checklist in the PR body (how to run tests locally / run CI).

---

## Safety & policy notes ⚠️
- Never add credentials, API keys, or secrets to the repo. If credentials are required, request guidance and use GitHub Secrets when requested.
- Do not add large binary assets without asking the owner.
- Avoid introducing heavy dependencies without justification and approval from the maintainer.

---

## Examples / snippets to include in PRs ✅
- Example README addition:
  ```md
  ## Development
  - Install: `python -m venv .venv && .venv/bin/pip install -r requirements.txt`
  - Test: `pytest` (or `npm test` for Node projects)
  ```
- Example CI step: run tests in one job using the known package manager for the chosen language.

---

## When you are unsure — ask first 🗣️
- Preferred language, testing framework, and CI expectations
- Licensing choice
- Any external services or APIs that should or should not be used

---

If anything here is unclear or you want different defaults (e.g., prefer Node over Python), tell me what to change and I will update this document. 

*Generated from repo contents on 2026-02-03 — minimal codebase detected; please provide next tasks or confirm design choices.*