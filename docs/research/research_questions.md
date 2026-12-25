# Research questions

Status: proposed. No experiment has been run yet.

## Working title

*Causal and bidirectional gap completion for air-drawn fingertip trajectories.*

The brief's title ("Occlusion-Aware ... Reconstruction") is kept as the
long-term direction. The first release uses synthetic gaps and does not model
occluders, so "occlusion-aware" would overclaim.

## Problem

A stroke is a sequence of points `p_t = (x_t, y_t)` with timestamps. A gap is a
contiguous interval `[a, b)` where no point is observed.

| Protocol | Model sees | Output | Use |
|---|---|---|---|
| Causal (online) | points before `a`, timestamps | points from `a`, one step at a time | live drawing during the gap |
| Bidirectional (offline) | points before `a` and from `b` onward | points in `[a, b)` | correcting the drawing after the hand returns |

The two are never compared as if they had the same information.

## Questions and hypotheses

| # | Question | Hypothesis (falsifiable) |
|---|---|---|
| RQ1 | How do classical baselines and small neural models compare as the gap grows, under each protocol? | Below about 100 ms, no neural model beats spline interpolation by a meaningful margin; on longer gaps with curvature it does |
| RQ2 | How much accuracy is lost when a model trained on Quick, Draw! is applied to in-air trajectories? | Error rises clearly in the in-air domain |
| RQ3 | Do augmentations (jitter, speed and frame-rate change) reduce that loss? | They reduce it, mainly for short gaps |
| RQ4 | Does error on synthetic gaps predict error on real occlusion? | Real occlusion is worse, because the tracker drifts before and after losing the hand |
| RQ5 | Can the chosen model meet a real-time budget on the target laptop? | Per-step inference stays well below one frame (33 ms) |

## Evaluation protocol (draft)

**Gap definitions**, reported separately:

- Duration: 100, 167, 333, 500, 1000 ms (3, 5, 10, 15, 30 frames at 30 Hz).
- Share of the stroke: 10, 20, 30, 40, 50 %.
- 2000 ms (60 frames) only where strokes are long enough.
- A gap needs enough observed context on the relevant side(s); strokes that are
  too short are excluded and counted.

**Baselines:** hold last position, constant velocity, Kalman filter (causal);
linear, cubic spline, Kalman smoother (bidirectional).

**Metrics**, computed on gap points only:

- ADE and FDE (FDE mainly for causal; a bidirectional model has a fixed end).
- RMSE.
- Chamfer, Hausdorff, discrete Fréchet and DTW for shape.
- Cost: latency (median and p95), parameters, model size, peak VRAM.

MPJPE applies to the later 21-landmark phase only.

**Coordinates:** resample to 30 Hz. Scale errors by the reference drawing's
bounding-box diagonal so drawings are comparable. Model *inputs* are normalised
with observed points only; for causal models, with past points only.

**Rigour:** split by drawing ID (Quick, Draw! has no writer ID; state this as a
limitation), writer-wise split where IDs exist, at least 3 seeds, bootstrap 95 %
confidence intervals over drawings, tuning on validation only, failure cases
reported.

**Real occlusion** (single user, case study, not a population claim). Ground truth
is the hard part, to be decided later:

1. Paste a virtual occluder onto clean recorded video and re-run the tracker; the
   clean run is the reference. Cheap and repeatable, but not physical occlusion.
2. A second, synchronised camera from another angle.
3. Tracing a shown template. Weak reference, because the hand does not follow it
   exactly.

## Out of scope for the first release

21-landmark models, graph networks, 3D drawing, depth, multi-participant data
(AirDraw-Occ), ONNX.
