# OpenProof v0 Architecture

**Status:** design baseline for local prototype; AWS deployment and Devpost submission are not performed.

## Purpose and boundary

OpenProof is a visual-evidence gate for an evacuation-route observation. It does not certify a route, determine legal compliance, or initiate an emergency response. Given only self-generated synthetic frames, it either keeps evidence available for human review, asks for a specific re-observation, or blocks automatic release.

The first build deliberately excludes customer data, CCTV, faces, external media, pre-trained models, and cloud credentials. The evaluation set is S-01 through S-07 with ten deterministic seed variants each (70 cases); it is a regression/demo set, not a claim of real-world generalization.

## Architecture

```mermaid
flowchart LR
    A["Synthetic scene generator\nS-01..S-07, fixed seed"] --> B["Frame package\nimage + viewpoint + timestamp"]
    B --> C["OpenCV 5 evidence extractors\nquality · sign · door · corridor · obstruction"]
    C --> D["Evidence contract evaluator\nEC-01..EC-09"]
    D --> E{"Decision policy"}
    E -->|"evidence complete"| F["EVIDENCE_SUFFICIENT\nreview packet"]
    E -->|"recoverable gap"| G["REOBSERVE\nspecific viewpoint / action"]
    E -->|"contradiction or risk"| H["HUMAN_REVIEW / RISK_OBSERVED\nno automatic release"]
    G --> I["Deterministic reshoot simulator"]
    I --> B
    B --> J["B0 single-frame baseline"]
    F --> K["Evaluation runner\nmetrics + traces"]
    H --> K
    J --> K
    K -. approved later .-> L["AWS deployment evidence\nS3 input · container service · logs"]
```

The AWS node is a target deployment shape only. It must not be described as deployed until an approved build produces AWS evidence. A likely later mapping is: private S3 prefixes for synthetic input and result packets, a container image running the evaluator, and metadata-only CloudWatch logs. CDK remains infrastructure-as-code only until human approval.

## Components and contracts

| Component | Current status | Input | Output | Safety boundary |
| --- | --- | --- | --- | --- |
| `scene_generator.py` | implemented | scenario ID, seed | frames and evaluation-only ground truth | uses OpenCV drawing primitives; no external data |
| `baseline.py` (B0) | implemented | frame list | `RELEASE` / `NO_RELEASE` | intentionally ignores multi-view/temporal gaps; never decides safety |
| Evidence extractors | planned | frame package | per-frame measurements | OpenCV 5 only; no model or personal data |
| Evidence-contract evaluator | planned | measurements across frames | failed EC IDs and coverage state | ground truth is never an input |
| Decision policy | planned | contract results | one bounded state and optional re-observation request | a contradiction/risk cannot auto-release |
| Evaluation runner | planned | S-01..S-07 results plus ground truth | aggregate metrics and metadata-only trace | records no images or secrets by default |

## Evidence contracts and decision policy

| Contract | Evidence required | Failure response |
| --- | --- | --- |
| EC-01 input integrity | non-empty frames, known viewpoint, monotonic timestamp | `HUMAN_REVIEW` |
| EC-02 frame quality | sufficient brightness and Laplacian sharpness over usable frames | `REOBSERVE: stable_relight` |
| EC-03 exit-sign visibility | sign candidate has adequate visible area | `REOBSERVE: close_reshoot` |
| EC-04 door visibility | door candidate has adequate visible area | `REOBSERVE: close_reshoot` |
| EC-05 corridor coverage | expected corridor region is observed | `REOBSERVE: opposite_angle` |
| EC-06 obstruction | material hazard/occluder is detected in corridor ROI | `RISK_OBSERVED` then `HUMAN_REVIEW` |
| EC-07 temporal consistency | more than one usable observation supports the claim | `REOBSERVE: stable_relight` |
| EC-08 multi-view agreement | observations do not contradict across viewpoints | `HUMAN_REVIEW` |
| EC-09 bounded retry | one deterministic re-observation may close a recoverable gap | unresolved gap becomes `HUMAN_REVIEW` |

Terminal states are `EVIDENCE_SUFFICIENT`, `HUMAN_REVIEW`, and `RISK_OBSERVED`; `REOBSERVE` is an intermediate, one-retry instruction. `EVIDENCE_SUFFICIENT` means only that the synthetic evidence package meets this prototype's contract. It is never a route-safety or compliance conclusion.

## B0 comparison and evaluation

B0 picks the sharpest individual frame and releases only when its color/shape candidate checks find a sign, door, and corridor. OpenProof must be measured against B0 on the same fixed 70 cases. The required evaluation record is: scenario/seed, B0 result, OpenProof final state, failed contracts, requested re-observation, re-observation result, elapsed time, OpenCV version, and input/config hashes. Do not assert a performance advantage before this runner is implemented and executed.

## Implementation sequence

1. Pin and verify the OpenCV 5 development environment without AWS access.
2. Implement evidence extractors and EC-01 through EC-09 with unit tests.
3. Implement the bounded re-observation loop and evaluation runner; execute all 70 deterministic cases against B0.
4. Review measured failure cases and only then decide whether an AWS deployment is justified.
5. With explicit human approval, create the AWS resources and retain deployment evidence separately from source code.

## Open risks and decisions

- **DECISION:** OpenCV output controls the next observation or blocks release; it is not a decorative dependency.
- **DECISION:** the initial prototype is intentionally model-free and synthetic-only.
- **HYPOTHESIS:** requesting the next-best observation will reduce false releases relative to B0. This requires measured results.
- **BLOCKED:** AWS deployment, Devpost registration, and submission require explicit human approval.
- **UNKNOWN:** production camera geometry, thresholds, and real-world performance; no real-world claim is allowed from the synthetic evaluation.
