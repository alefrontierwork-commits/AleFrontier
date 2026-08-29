# OpenProof

OpenProof is a synthetic-only OpenCV 5 evidence gate for evacuation-route observations. It never makes a safety or compliance claim; it identifies whether a generated scene needs another observation or human review.

Project source in this folder is licensed under Apache-2.0; OpenCV's Python package is also Apache-2.0.

## Reproducible environment

- Python: `3.12.10` (`.python-version`)
- Dependencies: `pip install -r requirements.txt`
- Execute the 70-case suite: `python openproof_pipeline.py --suite --output suite.json`
- Run tests: `python -m unittest discover -s . -p test_*.py -v`

## Scenario contract

| Scenario | Evidence gap | OpenProof result | Requested action |
| --- | --- | --- | --- |
| S-01 | Clear route marker | `EVIDENCE_SUFFICIENT` | `HUMAN_REVIEW` |
| S-02 | No marker | `REOBSERVE` | `REOBSERVE_ROUTE_MARKER` |
| S-03 | Marker occluded | `REOBSERVE` | `UNCOVER_ROUTE_MARKER` |
| S-04 | Frame blurred | `REOBSERVE` | `CAPTURE_SHARPER_FRAME` |
| S-05 | Route coverage too narrow | `REOBSERVE` | `CAPTURE_WIDER_ROUTE` |
| S-06 | Conflicting directions | `HUMAN_REVIEW` | `CONFIRM_DIRECTION_WITH_HUMAN` |
| S-07 | Route obstacle | `RISK_OBSERVED` | `REMOVE_OBSTACLE_AND_REOBSERVE` |

`B0` is an intentionally limited baseline: it accepts a single frame when Canny edge count is at least 100. OpenProof additionally measures sharpness, marker coverage, connected components, and a synthetic red-obstacle signal. All frames are generated in code with fixed seeds; no external or customer data is used. BGR input is mandatory because grayscale removes the red-obstacle risk channel and is rejected.

## Fixed synthetic regression contract

This is a regression contract, not a generalization evaluation. Each scenario has ten fixed-seed variants with only x/y translation of -2 to +2 pixels and route-marker thickness of 5 to 7 pixels. The scenario transformation itself is fixed. The recorded threshold margins are deliberately wide: S-04 sharpness 4.54–4.88 against `<200`; S-05 coverage 0.398–0.414 against `<0.50`; S-07 red pixels 435 against `>=20`. The 70 cases therefore demonstrate that the declared contract does not regress, not performance on real facility imagery.

## Architecture

```text
synthetic frame -> OpenCV 5 evidence gate -> versioned evidence JSON -> Lambda handler
                       |                         |
                       +-> B0 edge-only result    +-> fail-closed contract validation
```

AWS deployment is not included. `openproof_lambda.py` and `openproof_contract.py` are the two standard-library source files needed to consume a validated evidence event without packaging OpenCV.
