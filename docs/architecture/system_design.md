# System design

Status: design for the first release. Only the package skeleton exists.

## Overview

```mermaid
flowchart LR
    subgraph Browser["Browser (React + TypeScript + Vite)"]
        CAM[Webcam] --> MP[MediaPipe HandLandmarker]
        MP --> TIP[Index fingertip + status]
        CANVAS[Canvas]
    end
    subgraph Server["airdraw_server (FastAPI)"]
        WS[WebSocket endpoint]
        SES[Session state]
    end
    subgraph Core["airdraw (pure Python)"]
        PRE[Resample and normalise]
        PRED[Predictor]
    end
    TIP -- frames --> WS --> SES --> PRE --> PRED
    PRED -- predictions --> WS --> CANVAS
    TIP --> CANVAS
```

Training is separate and offline: datasets → preprocessing (the **same** `airdraw`
code) → gap masking → training → evaluation → weights loaded by a predictor.

## Changes to the brief's architecture

| Brief | Now | Why |
|---|---|---|
| OpenCV capture in Python | Browser camera and MediaPipe | No video upload, less latency, video stays private |
| 21 landmarks through the pipeline | Index fingertip only | First-release scope; protocol can be extended |
| One "tracking lost?" switch | Explicit per-frame status | Loss, pen-up and bad estimates are different things |
| Dataset storage inside the live loop | Separate recording step | Keeps runtime simple |

## Components

| Component | Responsibility | Must not |
|---|---|---|
| `frontend/` (Antigravity) | Camera, tracking, gestures, drawing, mirroring | Contain prediction logic |
| `src/airdraw_server/` | Protocol validation, sessions, calling the predictor | Contain model logic |
| `src/airdraw/` | Trajectory types, resampling, masking, predictors, metrics | Import web code |

The predictor interface will have two operations: **causal** (past → next points)
and **bidirectional** (past + future → gap). Classical baselines and neural
models implement the same interface, so they can be swapped and compared.

Modules are created when first needed, not in advance.

## The hard part: knowing there is a gap

HandLandmarker documents no per-landmark visibility score.

- **Hand not detected:** a clear gap.
- **Partial occlusion:** the tracker may still return a fingertip position that is
  a guess. Nothing in the output labels it as such.

The first release treats "no detection" as missing. Detecting unreliable points
(sudden jumps, unstable hand shape) needs an experiment with recorded occlusions.
This is a known limitation, not a solved step.

Pen state during a gap is also unknown. The design assumes drawing continued, and
stops predicting after a maximum gap length.

## Preprocessing

1. Convert normalised image coordinates to an aspect-correct space
   (`x * width / height`), otherwise shapes are distorted.
2. Resample by timestamp to 30 Hz. Camera frame times are irregular.
3. Normalise from observed points only (causal: past only).

Filtering (One Euro, EMA, Kalman) must be causal in the live path. A centred
Savitzky-Golay filter reads the future and is allowed only offline.

## Models

In order, each only if the previous one leaves room to improve:

1. Classical baselines (CPU, no training).
2. GRU and TCN.
3. Small Transformer.

## Feasibility on an RTX 4060 Laptop (8 GB) with 16 GB RAM

- Inputs are short sequences of a few values per step, and these models are
  small, so 8 GB of VRAM is expected to be ample. To be measured.
- The likelier limit is data handling: raw Quick, Draw! files are 200–440 MB per
  category. Start with a category subset and preprocess to compact arrays in a
  streaming pass.
- Mixed precision is available; gradient accumulation and checkpointing are
  probably unnecessary.
- MediaPipe runs in the browser and `detectForVideo` is synchronous. If drawing
  stutters, the frontend should move tracking to a Web Worker.

## Latency

Target, not yet measured: a prediction returns before the next frame (33 ms) on
localhost. Measure separately: tracking, transport, inference, rendering.

## Security and privacy

- Bind to `127.0.0.1` by default.
- Check the WebSocket `Origin` header; browsers do not apply CORS to WebSockets.
- Limit message size and buffered points per session.
- No frames leave the browser; the server stores nothing by default.

## Testing

Unit tests on the pure package with synthetic trajectories; integration tests for
the protocol with an in-process client; recorded coordinate files instead of a
camera. Coordinate recordings are personal data and stay out of Git.
