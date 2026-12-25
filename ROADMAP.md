# Roadmap

Staged work with no fixed deadline. A phase starts when the previous exit
criterion is met. All requirements in `docs/project_brief.md` are kept; the later
ones are listed at the end.

| Phase | Content | Done when | Owner | Status |
|---|---|---|---|---|
| 0. Foundation | Literature, design, rules, Python environment | PR reviewed and merged by the owner | Claude Code | In review |
| 1. Research core | Quick, Draw! subset loader, resampling, gap masking, metrics, classical baselines | Reproducible baseline table on a fixed split | Claude Code | Next |
| 2. Live loop | Server with a baseline predictor; minimal UI: tracking, drawing, gap display | A gap in live drawing is filled in the browser; latency measured | Claude Code, Antigravity | |
| 3. Neural models | GRU, TCN, small Transformer; augmentations; MLflow starts here | Neural vs baseline comparison with confidence intervals | Claude Code | |
| 4. In-air evaluation | In-air dataset (FMKit candidate), own recordings, real-occlusion case study | Domain-gap and real-occlusion results with failure analysis | Claude Code, owner | |
| 5. Release | arXiv paper, demo, optional Medium article | Results reproducible from the repository | All | |

GPT reviews and tests each phase.

Phases 1 and 2 can overlap: the UI only needs the protocol document.

## Phase 1 steps

1. Trajectory and gap data types.
2. Metrics, tested against hand-computed values.
3. Gap masking with leakage tests.
4. Quick, Draw! raw loader (category subset, streaming).
5. Classical baselines.
6. First entry in `EXPERIMENTS.md`.

## Later (kept from the brief)

- UI: two-finger erase, fist to stop, colour and thickness, clear, undo/redo, PNG
  and SVG export, jitter filtering, FPS, tracking-loss indicator.
- 3D drawing with Three.js, replay, model switching, live performance charts,
  uncertainty display.
- 21-landmark input, graph and attention models, feature and filter ablations.
- AirDraw-Occ with participants (deferred; needs consent and ethics process).
- ONNX export, quantisation, Docker.
