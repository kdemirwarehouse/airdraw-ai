# WebSocket protocol

**Version 1, draft.** Not implemented yet. This is the contract between
`frontend/` and `airdraw_server`.

## Transport

- URL: `ws://127.0.0.1:8000/ws/v1`
- One JSON object per text message, with a `type` field.
- The server rejects unknown origins and messages over 64 KiB.

## Coordinates and time

- `x`, `y`: MediaPipe normalised image coordinates of landmark 8, **not
  mirrored**. Mirroring is a display concern. Values may fall slightly outside
  `[0, 1]`.
- `width`, `height`: camera frame size, needed to restore the aspect ratio.
- `t`: milliseconds on the client's monotonic clock, strictly increasing within a
  stroke.
- `seq`: frame counter, strictly increasing within a stroke.

## Client → server

| `type` | Fields | Meaning |
|---|---|---|
| `hello` | `protocol_version`, `width`, `height` | First message |
| `stroke_start` | `stroke_id` | Pen down |
| `frame` | `stroke_id`, `seq`, `t`, `status`, `x`?, `y`? | One per processed camera frame |
| `stroke_end` | `stroke_id` | Pen up |

`status` is `"observed"` (with `x`, `y`) or `"missing"` (without them). Missing
frames must be sent: they carry the gap's timing.

## Server → client

| `type` | Fields | Meaning |
|---|---|---|
| `ready` | `protocol_version`, `predictor`, `max_gap_ms` | Reply to `hello` |
| `prediction` | `stroke_id`, `seq`, `t`, `x`, `y` | Causal estimate for one missing frame |
| `revision` | `stroke_id`, `points: [{seq, t, x, y}]` | Bidirectional result that replaces the causal points of a gap |
| `gap_timeout` | `stroke_id`, `seq` | Gap exceeded `max_gap_ms`; no more predictions until observed |
| `error` | `code`, `message`, `fatal` | See below |

## Sequence

```mermaid
sequenceDiagram
    participant C as Browser
    participant S as Server
    C->>S: hello
    S->>C: ready
    C->>S: stroke_start
    C->>S: frame (observed) ...
    C->>S: frame (missing)
    S->>C: prediction
    C->>S: frame (observed) ...
    S->>C: revision
    C->>S: stroke_end
```

The revision is sent after a few observed frames follow the gap. The exact number
is decided with the first bidirectional predictor. If the stroke ends first, the
causal points stay.

The client draws observed points from its own data and never waits for the
server to do so.

## Errors

| `code` | `fatal` | Cause |
|---|---|---|
| `unsupported_version` | yes | `protocol_version` not supported |
| `bad_message` | no | Invalid JSON or fields |
| `bad_state` | no | For example, a frame before `stroke_start` |
| `limit_exceeded` | yes | Message or stroke too large |

After a fatal error the server closes the connection. On reconnect the client
sends `hello` again; stroke state is not restored.

## Versioning

Adding an optional field is compatible. Removing or changing a field increases
`protocol_version` and the URL suffix. Sending 21 landmarks later will be a new
optional field.
