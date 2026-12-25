# AGENTS.md

Shared rules for every agent and person working in this repository.
`docs/project_brief.md` is the original brief; where it conflicts with
`DECISIONS.md`, **`DECISIONS.md` wins**.

## Project in one paragraph

AirDraw AI lets a user draw in the air in front of a webcam. When part of the
index-fingertip trajectory is missing, the system fills the gap. The first
release completes gaps in that single 2D trajectory. The other 20 hand landmarks,
3D drawing and custom data collection are later work.

## Ownership

| Area | Paths | Owner |
|---|---|---|
| Architecture, server, data, models | `src/`, `tests/`, `scripts/`, `docs/architecture/` | Claude Code |
| User interface | `frontend/` (not created yet) | Antigravity |
| Review and testing | all (read), `tests/` | GPT |

Do not edit another owner's area without saying so in the pull request.
`docs/architecture/websocket_protocol.md` is the contract between the interface
and the server. Change the document and both sides together, and bump
`protocol_version` on breaking changes.

## Architecture boundaries

- `airdraw` is the prediction package. It must not import web code (FastAPI,
  Starlette, uvicorn, `airdraw_server`). `tests/unit/test_import_boundary.py`
  enforces this.
- `airdraw_server` translates WebSocket messages to `airdraw` calls and holds no
  model logic.
- Camera frames stay in the browser. Only coordinates reach the server.

## Git

- Work on a feature branch. Never push to or merge into `main`. Open a pull request.
- Conventional Commits (`feat:`, `fix:`, `docs:`, `test:`, `chore:`, `ci:`).
- Commit and push after each small, meaningful change.
- Commit identity: `kdemirwarehouse <demirabdulkadir04@gmail.com>`.
- No `Co-Authored-By` trailers.
- Never write keys or tokens into any file.
- Do not delete or overwrite changes you did not make.

## Engineering

- Code, comments and documentation are in English. Explanations to the project
  owner are in Turkish and assume a second-year software engineering student.
- Type hints and docstrings on public code.
- Ask before adopting a new technology: compare the options first.
- Add a dependency only when code in the same change uses it, or the current
  roadmap phase needs it verified.

## Testing

```powershell
.venv\Scripts\python -m ruff check .
.venv\Scripts\python -m ruff format --check .
.venv\Scripts\python -m pytest
```

All tests pass before a pull request. Never hide, skip or weaken a failing test.
Tests must not need a physical camera or downloaded datasets.

## Research integrity

- Never invent a source, number or result. Mark what was not accessed or not
  verified.
- Keep causal (online) and bidirectional (offline) results in separate tables.
- No information from inside or after a gap may reach a causal model. This
  includes normalisation statistics.
- Fit anything learned on the training split only. Do not tune on the test split.
- Check a dataset's licence before downloading it for use, and record it in the
  literature review. Never commit data or weights.

## Keep these current

| File | Update when |
|---|---|
| `PROJECT_STATUS.md` | end of every working session |
| `DECISIONS.md` | a decision is made or reversed |
| `EXPERIMENTS.md` | an experiment is run |
| `CHANGELOG.md` | behaviour or structure changes |
| `ROADMAP.md`, `README.md` | scope or setup changes |
| `docs/literature/literature_review.md` | a source is added; it is the only literature file |
