# Decisions

Newest decisions go at the bottom. These override `docs/project_brief.md`.
Status: **Accepted** (decided by the owner), **Proposed** (needs the owner),
**Default** (chosen by an agent within its area; easy to change).

| # | Date | Decision | Reason | Status |
|---|---|---|---|---|
| D1 | 2026-12-25 | Keep all requirements, deliver in stages, no fixed 2–3 month limit | Quality over deadline | Accepted |
| D2 | 2026-12-25 | First release completes gaps in the index-fingertip trajectory; 21 landmarks later | Smallest testable research question | Accepted |
| D3 | 2026-12-25 | Train on open datasets; AirDraw-Occ deferred; real occlusion tested only with the owner's data | No participants available | Accepted |
| D4 | 2026-12-25 | React + TypeScript + Vite; MediaPipe in the browser; FastAPI server over WebSocket; prediction in a web-independent Python package | Separation of UI, transport and model | Accepted |
| D5 | 2026-12-25 | PyTorch; MLflow when experiments start; no ONNX for now | Add tools when needed | Accepted |
| D6 | 2026-12-25 | Publication target: arXiv, possibly Medium | | Accepted |
| D7 | 2026-12-25 | Claude Code: architecture, server, data, models. Antigravity: UI. GPT: review and testing | | Accepted |
| D8 | 2026-12-25 | `venv` + `pip` with `pyproject.toml`; layout `src/airdraw` and `src/airdraw_server` (replaces the brief's `backend/`) | Standard tools, no extra technology | Default |
| D9 | 2026-12-25 | Python 3.12, PyTorch 2.16 (CUDA 13.2 build) | Verified on the target laptop | Default |
| D10 | 2026-12-25 | JSON messages over WebSocket | Readable; the data rate is tiny | Default |
| D11 | 2026-12-25 | Minimal GitHub Actions workflow: Ruff and pytest without PyTorch | Check every pull request | Default |
| D12 | 2026-12-25 | Primary training data: Quick, Draw! **raw** files (CC BY 4.0) | Only checked open option with timed strokes at scale | Accepted |
| D13 | 2026-12-25 | Do not use WiTA or AirLetters in the first release | WiTA states no licence; AirLetters forbids combining with self-collected data and is video only | Accepted |
| D14 | 2026-12-25 | Evaluate FMKit word-210 as the in-air test set | CC BY 4.0 and writer IDs; format still unverified | Accepted |
| D15 | 2026-12-26 | Keep the brief's title: "Occlusion-Aware Air Drawing Reconstruction Using Lightweight Spatio-Temporal Neural Networks" (a proposed retitle was declined) | Owner's choice | Accepted |
| D16 | 2026-12-26 | The project name stays AirDraw AI, repository `kdemirwarehouse/airdraw-ai` (another user's `AirDraw-AI` repository is unrelated) | Owner's choice | Accepted |

## Open, to decide later

- How to get ground truth for real occlusion (see research questions).
