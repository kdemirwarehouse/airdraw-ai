# Literature review

The only literature file of this project. Last updated 2026-12-25.

This is a targeted first pass, **not a systematic review**. "We did not find"
means not found in these web searches, not that it does not exist.

Access levels used below:

| Mark | Meaning |
|---|---|
| **[F]** | Full or substantial text read |
| **[A]** | Abstract only |
| **[S]** | Search-result summary only; the source was not opened |
| **[X]** | Could not be accessed |

Pages were read through a fetch tool that summarises long documents. Re-check
any number against the original before citing it in a paper.

## 1. Critical assessment of the idea

**Feasible:** yes. **Novel as originally stated:** no.

- Filling missing motion is well studied: time-series imputation, hand-motion
  priors that infill occluded frames, and sketch completion all do it.
- "Occlusion-aware" is more than the first release will show. It fills gaps in a
  coordinate sequence; it does not model the occluder, and training gaps are
  synthetic.
- Short gaps of a few frames are probably well handled by linear or spline
  interpolation. A neural model has to earn its place on longer, curved gaps.
- Long gaps are ambiguous: several completions are equally plausible, so a single
  "correct" answer is partly unobservable.
- During a gap nobody can know whether the user kept drawing or moved the hand
  without drawing.

**What could be a contribution** (hypotheses, to be confirmed by experiments):

1. A reproducible benchmark of fingertip gap completion that keeps causal
   (online) and bidirectional (offline) protocols apart.
2. A measurement of how well models trained on pen/mouse drawings transfer to
   in-air trajectories.
3. A comparison of synthetic gaps with real occlusion (single-user case study).
4. A small model that runs in real time, reported with its cost.

A realistic arXiv paper is an honest empirical study, not a new architecture.

## 2. AirSketch: the closest project

Lim, Cui, Rawat, Lim. *AirSketch: Generative Motion to Sketch.* NeurIPS 2024
(venue taken from the authors' code repository).
[arXiv:2407.08906](https://arxiv.org/abs/2407.08906) **[F]** (v2),
[code](https://github.com/hxgr4ce/AirSketch) (README read).

- **Problem:** turn a very noisy hand-tracked air drawing into a clean sketch of
  the intended category.
- **Data:** self-supervised on about 60K Quick, Draw! sketches with synthetic
  noise. Evaluation on 5,000 synthetic pairs and 500 real video–sketch pairs.
- **Model:** Stable Diffusion XL with ControlNet (image in, image out). Trained on
  two H100 GPUs.
- **Metrics and results (real set, seen classes):** SSIM 0.55 → 0.64, Chamfer
  distance 32.36 → 25.46 (tracking input → generated output).
- **Limitations:** assumes simple sketches; no runtime or latency reported.
- **Gaps:** the noise model covers jitter, spikes, distortion and false strokes.
  Missing frames, tracking loss and occlusion are **not modelled or evaluated**.
  Random erasing is mentioned for sketch completion, shown only qualitatively.

| | AirSketch | AirDraw AI (first release) |
|---|---|---|
| Task | Clean up and redraw | Fill a missing interval |
| Representation | Raster image | Timed 2D point sequence |
| Keeps the user's observed points | No, the image is regenerated | Yes, only the gap is predicted |
| Needs the object category | Uses a text prompt | No |
| Online (causal) prediction | Not considered | Core protocol |
| Evaluation | Whole-image similarity | Error inside the gap |
| Model scale | SDXL, H100 | Small sequence model, RTX 4060 |

**Do not claim** to be the first to use Quick, Draw! augmentation for air drawing,
or the first MediaPipe air-drawing system with a learned correction model.

**Reuse:** the repository declares no licence, so do not copy its code or data.
It links a real hand-motion dataset on Google Drive (contents not checked);
using it would need the authors' permission. The dataset link printed in the
paper (`hxgr4ce/DoodleFusion`) returned 404 on 2026-12-25.

## 3. Sketch and handwriting completion

| Work | Access | What it does | Relation to us |
|---|---|---|---|
| Ha & Eck, *A Neural Representation of Sketch Drawings* (SketchRNN), 2017, [arXiv:1704.03477](https://arxiv.org/abs/1704.03477) | [A] | RNN generating stroke sequences from Quick, Draw! data | Can continue an unfinished drawing; causal completion baseline idea |
| Su et al., *SketchHealer*, BMVC 2020, [PDF](https://qugank.github.io/papers/SketchHealer.pdf) | [S] (file too large to fetch) | Recreates a vector sketch from incomplete parts (graph to sequence) | Very close in spirit; generates a new sketch instead of filling a timed gap |
| *SketchKnitter*, ICLR 2023, [OpenReview](https://openreview.net/pdf/aa51f28767b5d95ceced7af0c79780b06d2fd1e0.pdf) | [S] (blocked) | Sketch healing baseline comparison | Same |
| *Sketchformer*, CVPR 2020, [paper](https://openaccess.thecvf.com/content_CVPR_2020/papers/Ribeiro_Sketchformer_Transformer-Based_Representation_for_Sketched_Structure_CVPR_2020_paper.pdf) | [S] | Transformer on stroke sequences (classification, reconstruction) | Possible encoder design |
| Utintu, Basu, Song, *Stroke-JEPA*, 2026, [arXiv:2612.18513](https://arxiv.org/abs/2612.18513) | [A] | Predicts the embedding of the next stroke; selects a missing stroke | Whole strokes, not a gap inside a stroke |
| Greydanus, *PenGPT*, 2026, [arXiv:2611.38036](https://arxiv.org/abs/2611.38036) | [A] | Autoregressive transformer over pen moves | Generation, not gap filling |

**Difference to check before writing a paper:** read SketchHealer and SketchKnitter
in full.

## 4. Hand motion denoising and reconstruction (brief's starting list)

| Work | Access | Summary | Relation to us |
|---|---|---|---|
| Zhou et al., *STGAE*, ISMAR 2021, DOI 10.1109/ISMAR52148.2021.00018, [code](https://github.com/ZhouKanglei/STGAE) | [X] brief's PDF returns 404; [S] | Spatial-temporal graph auto-encoder removing noise and occlusion errors from hand joints | Relevant for the later 21-landmark phase |
| *Finger Air Writing – Movement Reconstruction with Low-cost IMU Sensor*, [ResearchGate](https://www.researchgate.net/publication/353800761_Finger_Air_Writing_-_Movement_Reconstruction_with_Low-cost_IMU_Sensor) | [X] DFKI page returns 403; [S] | Rebuilds the written path from an IMU on the finger | "Reconstruction" means sensor-to-trajectory, not gap filling. Authors, venue and year unverified |
| Duran et al., *HMP*, WACV 2024, [arXiv:2312.16737](https://arxiv.org/abs/2312.16737) | [F] partial | Learned hand-motion prior; optimises 3D pose and infills occluded frames. HO3D-OCC PA-MPJPE 15.3 → 12.6 mm | 3D mesh, offline optimisation. Data: AMASS, HO3D, DexYCB |
| Zhang et al., *HaWoR*, [arXiv:2501.02973](https://arxiv.org/abs/2501.02973) | [A] | World-space hand motion from egocentric video with a motion infiller | Out-of-view infilling in 3D; no numbers read |
| Yu, Zafeiriou, Birdal, *Dyn-HaMR*, [arXiv:2412.12861](https://arxiv.org/abs/2412.12861) | [F] partial | Three-stage optimisation for two-hand 4D motion with a moving camera | Offline, minutes per 128-frame clip on an A100; not real time |

All of these work on 3D hand pose. None of the parts we read addresses a 2D
drawing trajectory in real time.

## 5. Air-writing

| Work | Access | Summary |
|---|---|---|
| Kim et al., *Writing in The Air* (WiTA), 2021, [arXiv:2104.09021](https://arxiv.org/abs/2104.09021) | [A] + repo | Text recognition from finger-movement video (3D CNN), 209,926 clips, 122 participants |
| Dagli et al., *AirLetters*, 2024, [arXiv:2410.02921](https://arxiv.org/abs/2410.02921) | [F] | Video classification of characters drawn in air, 161,652 clips, 1,781 workers |
| Al Abir et al., *Air-Writing Recognition with the Choice of Proper Interpolation*, Sensors 2021, [MDPI](https://www.mdpi.com/1424-8220/21/24/8407) | [F] partial | Interpolation used to resample sequences to a fixed length, **not** to fill gaps |
| Mukherjee et al., fingertip detection and tracking for air-writing, [arXiv:1809.03016](https://arxiv.org/abs/1809.03016) | [S] | Reports degraded performance under large hand occlusion |
| *Unconstrained Air-Writing for Real-World* (AWCV-100K), [arXiv:2412.19537](https://arxiv.org/abs/2412.19537) | [S] | Video benchmark for recognition |

These study **recognition**. We did not find air-writing work that evaluates gap
completion.

## 6. General imputation and tracking

- Deep imputation methods such as BRITS (bidirectional RNN), SAITS
  (self-attention) and CSDI (diffusion) are candidate offline baselines. Seen
  only through a [survey](https://arxiv.org/abs/2402.04059) **[S]**; original
  papers not opened. [PyPOTS](https://github.com/WenjieDu/PyPOTS) (BSD-3-Clause)
  implements such models.
- Zhang et al., *MediaPipe Hands*, 2020,
  [arXiv:2006.10214](https://arxiv.org/abs/2006.10214) **[A]**: palm detector plus
  21-landmark model from one RGB camera.
- [HandLandmarker documentation](https://developers.google.com/edge/mediapipe/solutions/vision/hand_landmarker/web_js)
  **[F]**: outputs handedness and landmarks. It lists **no per-landmark
  visibility or occlusion score**. `detectForVideo` is synchronous.

## 7. Similar GitHub projects

| Repository | Note | Access |
|---|---|---|
| [saminul-amin/air-script](https://github.com/saminul-amin/air-script) | Browser MediaPipe + character CNN + FastAPI; close to our architecture | [S] |
| [sathvikkasanagpttu/AirDraw-AI](https://github.com/sathvikkasanagpttu/AirDraw-AI) | One-Euro filter and a rule-based tracking-loss state machine. **Same name as this project** | [S] |
| [kaif2003-web/AirCanvas](https://github.com/kaif2003-web/AirCanvas) | Velocity-adaptive smoothing | [S] |
| [shubham0204/AirDrawing-MediaPipe-Android](https://github.com/shubham0204/AirDrawing-MediaPipe-Android) | Android demo, Apache-2.0 | metadata |

In the searches we ran we found many MediaPipe air canvases and none that fills
gaps with a learned model.

## 8. Reference projects from the brief

| Reference | Content | Use for us |
|---|---|---|
| [Body-controlled flight demo](https://www.linkedin.com/posts/subhanshu-dwivedi-820ba6225_webgl-computervision-aiengineering-ugcPost-7541543643413848064-Haht/) **[F]** | WebGL2 game driven by MediaPipe body pose; author reports about 13 ms per frame on an Apple M5 | Presentation and performance ideas; not about hands |
| [Finger counter](https://www.linkedin.com/posts/goraksha-lad-a10039443_python-opencv-mediapipe-ugcPost-7540035666395471872-jgSu/) **[F]** | Rule-based finger counting with 21 landmarks | Gesture rules such as raised-finger checks |
| [YouTube video](https://www.youtube.com/watch?v=KoA6xGyldRg) **[X]** | Only the title could be read | Inspiration only; its technical claims are unverified |

## 9. Open datasets

Checked on 2026-12-25. Re-check each licence before download.

| Dataset | Licence of the data | Content | Writer IDs | Verdict |
|---|---|---|---|---|
| [Quick, Draw!](https://github.com/googlecreativelab/quickdraw-dataset) | CC BY 4.0 | Raw: strokes with x, y, t (ms). 345 classes, about 50M drawings. Simplified files drop time | No | **Primary training data** (raw files) |
| [FMKit word-210](https://github.com/duolu/fmkit) | CC BY 4.0 (this subset) | In-air handwriting, Leap Motion and data glove, 10 writers, about 42,000 samples | Yes | **Candidate in-air test set**; file format and timestamps unverified |
| [WiTA](https://github.com/Uehwan/WiTA) | **None stated** | Video only | Participants | Do not use until the authors state a licence |
| [AirLetters](https://www.qualcomm.com/developer/software/airletters-dataset) | [Qualcomm research licence](https://www.qualcomm.com/content/dam/qcomm-martech/dm-assets/documents/Dataset-Research-License_airletters.pdf) | Video only | Worker IDs | Not for the first release, see below |
| 6DMG | Unverified **[X]** | In-air motion and characters | — | Site timed out |
| UJI Pen Characters, IAM-OnDB | Unverified **[X]** | Pen data | — | Not needed now |

**AirLetters licence, main limits** (agreement dated 10.21.2024, read in full):
non-commercial, internal research use; the data may not be redistributed; it may
not be combined with third-party data or data you collected from people (clause
3(iv)); trained models may not allow the data to be derived; rights end, and
results must be deleted, if the agreement is terminated. It also needs video
processing to get fingertip paths.

**Quick, Draw! cautions**

- Drawn with mouse or touch, not in the air: a clear domain gap.
- Fast. In the first 111 drawings of `circle` the median duration was 1.4 s and
  the median time between points 13 ms. This is a tiny sample, but it shows that
  a 60-frame (2 s) gap can be longer than a whole drawing.
- Raw files are large: 200–440 MB per category for the five checked. Use a subset.
- No writer ID, so a writer-independent split is impossible on this dataset.

## 10. Open questions for the next pass

- Read SketchHealer, SketchKnitter and STGAE in full.
- Search digital-ink / online-handwriting infilling and pointer-trajectory
  prediction for latency compensation.
- Verify FMKit word-210 format, sampling rate and timestamps.
