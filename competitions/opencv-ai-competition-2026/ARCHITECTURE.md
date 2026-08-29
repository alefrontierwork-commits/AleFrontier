# OpenProof Architecture

**Scope of this document:** the OpenCV AI Competition 2026 entry `OpenProof`.
**Status date:** 2026-08-29.
**Truth rule:** every component below is marked `IMPLEMENTED`, `PLANNED`, or `NOT STARTED`.
A `PLANNED` box has no running code and no measured result; nothing in this document
claims an AWS deployment, a safety certification, or real-world performance.

This document is written in English because it is a submission asset for an
English-language competition. The Korean work record lives in
`docs/obsidian-updates/프로젝트 A-1 OpenCV AI Competition 2026.md`.

## 1. Problem and boundary

OpenProof is an **active visual-evidence gate** for evacuation-route observations.
It does not decide whether a route is safe. It decides whether the visual evidence
in front of it is good enough for a human to judge, and when it is not, it names the
one specific observation that would close the gap.

| | In scope | Out of scope |
| --- | --- | --- |
| Input | Project-generated synthetic BGR frames | Real CCTV, customer photos, third-party datasets |
| Output | Evidence decision + requested next observation | Safety certification, compliance verdict, incident prevention claim |
| Human role | Final judgement on every `HUMAN_REVIEW` and `RISK_OBSERVED` | Automated approval of any route |
| Deployment | Local, reproducible, fixed dependencies | Live monitoring, real-time streaming |

The gate is deliberately biased toward asking for more evidence. Every failure mode
in the contract resolves to "observe again" or "a human looks at this", never to
"approved".

## 2. Component diagram

The two boxes that satisfy the competition's mandatory technologies are marked
`[OpenCV 5]` and `[AWS]`.

```text
┌─────────────────────────────────────────────────────────────────────────┐
│ A. Scene source                     openproof_pipeline.synthetic_frame  │
│    IMPLEMENTED · seeded numpy RNG · 128x128x3 uint8 BGR · S-01..S-07    │
│    No file, URL, camera, or dataset is ever read.                       │
└───────────────────────────────┬─────────────────────────────────────────┘
                                │ np.ndarray (BGR, uint8)
                                ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ B. Input guard                      openproof_pipeline._require_frame   │
│    IMPLEMENTED · rejects non-uint8, wrong shape, and grayscale input    │
│    Grayscale is rejected, not downgraded: it removes the red channel    │
│    that carries the obstacle risk signal.                               │
└───────────────────────────────┬─────────────────────────────────────────┘
                                │
                ┌───────────────┴────────────────┐
                ▼                                ▼
┌───────────────────────────────┐  ┌──────────────────────────────────────┐
│ C. B0 baseline    [OpenCV 5]  │  │ D. Evidence gate        [OpenCV 5]   │
│    IMPLEMENTED                │  │    IMPLEMENTED                       │
│    Canny edge count only.     │  │    Canny + Laplacian variance +      │
│    Accepts a single frame at  │  │    threshold + connectedComponents-  │
│    >= 100 edge pixels.        │  │    WithStats + red-channel mask.     │
│    Exists to be beaten, not   │  │    Version-gated: refuses to run on  │
│    shipped.                   │  │    any cv2 major version except 5.   │
└───────────────┬───────────────┘  └──────────────────┬───────────────────┘
                │ Decision                            │ Evidence (10 fields)
                │                                     ▼
                │                  ┌──────────────────────────────────────┐
                │                  │ E. Evidence contract v1              │
                │                  │    openproof_contract.py             │
                │                  │    IMPLEMENTED · stdlib only         │
                │                  │    4 decisions x 7 next-actions,     │
                │                  │    with the legal pairing map.       │
                │                  └──────────────────┬───────────────────┘
                │                                     │ JSON event
                ▼                                     ▼
┌───────────────────────────────┐  ┌──────────────────────────────────────┐
│ F. Regression harness         │  │ G. Evidence consumer           [AWS] │
│    IMPLEMENTED                │  │    openproof_lambda.lambda_handler   │
│    70 fixed cases, compared   │  │    IMPLEMENTED as a Lambda-shaped    │
│    against both C and D.      │  │    handler; NOT DEPLOYED.            │
│    Wired into scripts/        │  │    stdlib only, no OpenCV, no numpy. │
│    verify.ps1.                │  │    Fail-closed on every violation.   │
└───────────────────────────────┘  └──────────────────┬───────────────────┘
                                                      │ 200 + {decision, next_action}
                                                      ▼
                                   ┌──────────────────────────────────────┐
                                   │ H. Human review surface        [AWS] │
                                   │    PLANNED · no code, no account     │
                                   │    CDK stack, API Gateway route,     │
                                   │    CloudWatch evidence log.          │
                                   │    Requires explicit human approval  │
                                   │    for cost and credentials.         │
                                   └──────────────────────────────────────┘
```

```mermaid
flowchart TD
    A["A. Synthetic scene source<br/>seeded RNG · S-01..S-07"] --> B["B. Input guard<br/>BGR uint8 128x128 only"]
    B --> C["C. B0 baseline<br/>OpenCV 5 · Canny edge count"]
    B --> D["D. Evidence gate<br/>OpenCV 5 · 5 measured features"]
    D --> E["E. Evidence contract v1<br/>decision x next_action map"]
    E --> G["G. Lambda handler<br/>AWS-shaped · fail-closed · NOT DEPLOYED"]
    C --> F["F. 70-case regression harness"]
    D --> F
    G --> H["H. Human review surface<br/>PLANNED · needs approval"]
```

## 3. Where OpenCV 5 does the actual work

OpenCV 5 is not decoration here: every field the decision depends on comes out of a
`cv2` call, and the gate refuses to run on any other major version
(`openproof_pipeline.analyze_frame` raises `RuntimeError` unless `cv2.__version__`
starts with `5.`).

| Measured field | OpenCV 5 call | What it answers |
| --- | --- | --- |
| `edge_pixels` | `cv2.Canny(gray, 50, 150)` | Is there any route structure in the frame at all? |
| `sharpness` | `cv2.Laplacian(gray, cv2.CV_64F).var()` | Is the frame sharp enough to trust the structure? |
| `component_count`, `coverage` | `cv2.threshold` + `cv2.connectedComponentsWithStats` | How many marker parts are there, and how much of the route width do they span? |
| `red_pixels` | BGR channel mask on the raw frame | Is there an obstacle-coloured object on the route? |
| `frame_sha256` | `hashlib` over the exact analysed array | Which precise frame produced this decision? |

`cv2.arrowedLine`, `cv2.rectangle`, and `cv2.GaussianBlur` additionally build the
synthetic scenes, so the scene source and the analyser share one library version.

## 4. Decision ladder

The order matters and is fixed. Risk outranks quality; quality outranks completeness.

```text
red_pixels >= 20            -> RISK_OBSERVED      -> REMOVE_OBSTACLE_AND_REOBSERVE
edge_pixels < 100           -> REOBSERVE          -> REOBSERVE_ROUTE_MARKER
sharpness   < 200           -> REOBSERVE          -> CAPTURE_SHARPER_FRAME
coverage    < 0.50          -> REOBSERVE          -> CAPTURE_WIDER_ROUTE
>= 2 parts, y-spread > 20   -> HUMAN_REVIEW       -> CONFIRM_DIRECTION_WITH_HUMAN
>= 2 parts, y-spread <= 20  -> REOBSERVE          -> UNCOVER_ROUTE_MARKER
otherwise                   -> EVIDENCE_SUFFICIENT-> HUMAN_REVIEW
```

Note that the terminal state of the *best* case is still `HUMAN_REVIEW`. There is no
path through this system that ends in an automatic approval.

## 5. Evidence event — the interface between vision and cloud

One versioned JSON object crosses the boundary. It is the only thing the AWS side
ever sees, which is why the handler needs neither OpenCV nor numpy.

```json
{
  "schema_version": 1,
  "opencv_version": "5.0.0",
  "frame_sha256": "<64 lowercase hex chars>",
  "edge_pixels": 286,
  "sharpness": 4321.55,
  "coverage": 0.688,
  "component_count": 1,
  "red_pixels": 0,
  "decision": "EVIDENCE_SUFFICIENT",
  "next_action": "HUMAN_REVIEW"
}
```

`openproof_lambda.lambda_handler` is fail-closed by construction. It rejects, with
`ValueError`, an event that has a missing key, an *extra* key (the key set must match
exactly), a wrong type, a boolean smuggled in as an int, a negative measurement, a
`schema_version` other than `1`, an `opencv_version` not starting with `5.`, a
malformed SHA-256, an unknown decision or action, or a decision/action pair the
contract does not allow — for example `EVIDENCE_SUFFICIENT` combined with
`REMOVE_OBSTACLE_AND_REOBSERVE`.

## 6. AWS component — what exists and what does not

| Piece | Status | Evidence / blocker |
| --- | --- | --- |
| Lambda-compatible handler signature and response shape | `IMPLEMENTED` | `openproof_lambda.py`, exercised by all 70 suite events |
| Zero-dependency deployment surface (stdlib only) | `IMPLEMENTED` | Handler imports `json`, `re`, and the contract module only |
| Actual Lambda function, CDK stack, API Gateway, CloudWatch | `NOT STARTED` | No AWS account, permission, or budget approval. Creating resources is an external action requiring explicit human approval. |
| OpenCV inside Lambda (layer or container image) | `NOT STARTED` | Deliberately avoided: package size and native-dependency risk are unverified. The split above exists so this risk is not on the critical path. |

The competition requires a meaningful AWS component in the final submission. The
honest current position is: the contract that AWS would consume is implemented and
tested; the deployment is not done, and this document does not pretend otherwise.

## 7. Verification design

| Layer | What it proves | Result (2026-08-29) |
| --- | --- | --- |
| Unit tests (`test_openproof_pipeline.py`) | Version gate, grayscale rejection, contract rejections, suite integrity | 5 passed |
| 70-case suite (`--suite`) | The fixed contract does not regress | 70/70 expected decision+action pairs |
| B0 comparison | The simple baseline is genuinely insufficient | 50 of 70 cases falsely `EVIDENCE_SUFFICIENT` |
| Repository gate (`scripts/verify.ps1`) | Competition tests run with every repo change | included since 2026-08-29 |

## 8. Limits — stated deliberately

- The 70 cases are a **regression contract, not a generalization result**. Variation
  is limited to ±2 px translation and 5–7 px line thickness; the scenario
  transformation itself is fixed.
- Threshold margins are wide by design (S-04 sharpness 4.54–4.88 against `<200`;
  S-05 coverage 0.398–0.414 against `<0.50`; S-07 red pixels 435 against `>=20`).
  Wide margins prove the contract is stable; they say nothing about a real facility.
- The red-channel obstacle signal is a synthetic convention. On real imagery it would
  be a colour heuristic, not an obstacle detector.
- No real facility image has ever been run through this system, and no claim about
  safety, compliance, or accident prevention is made or implied.

## 9. Next architectural decisions

1. Keep the OpenCV side and the AWS side split across the JSON contract. Only revisit
   if a measured requirement forces OpenCV into Lambda.
2. Add a scenario to the fixed contract only when a reproducible failure demands it,
   not to inflate the case count.
3. Deployment (component H) proceeds only after explicit human approval of AWS
   account, permissions, and budget — tracked as a separate task.
