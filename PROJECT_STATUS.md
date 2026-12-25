# Project status

Last updated: 2026-12-26. Phase 0 (foundation) is in review:
[PR #1](https://github.com/kdemirwarehouse/airdraw-ai/pull/1).

## Done this session

- Critical assessment, literature and similar-project review, dataset licence
  check: `docs/literature/literature_review.md`.
- Research questions, system design, WebSocket protocol v1 draft.
- Agent rules, roadmap, decision and experiment logs, changelog, README.
- Python package skeleton, three tests, Ruff, CI.

No model was trained, no UI or server logic was written.

## Verified

| Item | Result |
|---|---|
| Python | 3.12.10 |
| PyTorch | 2.16.0+cu132, CUDA available, RTX 4060 Laptop, GRU mixed-precision step |
| Libraries | NumPy 2.5.5, FastAPI 0.168.5, Starlette 1.11.2, uvicorn 0.58.0, `pip check` clean |
| Local checks | Ruff clean, 3 tests passed |
| CI (no PyTorch) | Passed on PR #1 |

## Decisions

See `DECISIONS.md`. Decided by the owner on 2026-12-26:

- D12-D14 accepted: Quick, Draw! raw files for training; WiTA and AirLetters
  left out of the first release; FMKit word-210 to be evaluated for in-air tests.
- D15: the brief's title stays.

## Problems and risks

- Gap filling is not new on its own; the contribution must come from careful
  evaluation.
- AirSketch does not handle missing frames, but SketchHealer and SketchKnitter
  (incomplete sketches) have not been read in full yet.
- Quick, Draw! differs from in-air motion (faster, no writer IDs).
- MediaPipe gives no per-landmark visibility, so detecting partial occlusion is
  unsolved.
- WiTA has no stated licence; AirLetters terms are restrictive.
- Not accessed: the STGAE PDF, the DFKI page, 6DMG, the content of the YouTube
  reference. FMKit's data format is unverified.
- A GitHub project named `AirDraw-AI` already exists.

## Concepts to learn next

1. **Interpolation vs extrapolation:** filling between two known points is much
   easier than predicting forward.
2. **Causal vs bidirectional models:** what the model is allowed to see.
3. **Data leakage:** for example, normalising with the whole drawing's bounding
   box tells the model where the hidden part goes.
4. **Baselines:** a neural model means something only compared with a simple one.
5. **Resampling:** turning irregular timestamps into a fixed rate.
6. **ADE / FDE:** mean and final position error.

## Next goal

Phase 1, first steps: trajectory and gap data types, metrics and gap masking with
tests, on synthetic data only. Then the Quick, Draw! loader and classical
baselines.
