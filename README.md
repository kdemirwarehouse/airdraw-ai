# AirDraw AI

Draw in the air in front of a webcam. When part of your index-fingertip path is
missing, AirDraw AI fills the gap.

**Status: research foundation.** There is no tracking UI, server or model yet.
See [PROJECT_STATUS.md](PROJECT_STATUS.md).

## Planned design

```mermaid
flowchart LR
    A[Webcam] --> B[MediaPipe in the browser] --> C[WebSocket] --> D[FastAPI] --> E[airdraw predictor]
    E --> D --> C --> F[Canvas]
```

The first release completes gaps in one 2D trajectory, online (past only) and
offline (past and future), and compares small neural models with classical
baselines.

## Setup (Windows, PowerShell)

Requires Python 3.12.

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python -m pip install --upgrade pip
```

With an NVIDIA GPU, install PyTorch from the CUDA index first (large download):

```powershell
.venv\Scripts\python -m pip install "torch==2.16.0" --index-url https://download.pytorch.org/whl/cu132
.venv\Scripts\python -m pip install -e ".[server,train,dev]"
```

Without PyTorch, install `-e ".[server,dev]"`; the GPU test is then skipped.

## Checks

```powershell
.venv\Scripts\python -m ruff check .
.venv\Scripts\python -m ruff format --check .
.venv\Scripts\python -m pytest
```

## Layout

| Path | Content |
|---|---|
| `src/airdraw/` | Prediction package, no web code |
| `src/airdraw_server/` | WebSocket server (placeholder) |
| `tests/` | Unit and integration tests |
| `docs/` | Brief, literature, architecture, research questions |

## Documents

[Roadmap](ROADMAP.md) · [Decisions](DECISIONS.md) ·
[Experiments](EXPERIMENTS.md) · [Changelog](CHANGELOG.md) ·
[Literature](docs/literature/literature_review.md) ·
[System design](docs/architecture/system_design.md) ·
[Protocol](docs/architecture/websocket_protocol.md) ·
[Research questions](docs/research/research_questions.md) ·
[Agent rules](AGENTS.md)
