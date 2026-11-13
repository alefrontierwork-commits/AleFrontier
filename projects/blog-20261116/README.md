# 2026-11-16 to 2026-11-29 specialist blog projects

This package follows the later Notion `전체 블로그 관리` schedule. It contains ten project artifacts and ten Korean publication drafts. Publication is not part of this package. No metered Claude API call, AWS resource creation, or purchase was made.

| Week | Channel | Project artifact | Draft | Verified here |
| --- | --- | --- | --- | --- |
| 1 | Anthropic/Claude | `claude/checklist.py`, `sample.json`, `PROMPT.md` | `drafts/01-claude-checklist.md` | Local checklist tests; Claude output not tested |
| 1 | Unity | `unity/Assets/Scripts/TopDownMover.cs`, `MovementDemo.unity` | `drafts/02-unity-movement.md` | Unity editor compiled and saved scene; Play Mode input not tested |
| 1 | NVIDIA | `nvidia/diagnose.py` | `drafts/03-nvidia-gpu-check.md` | Script ran; this machine had no `nvidia-smi` or PyTorch |
| 1 | AWS | `aws/iam_review.py`, `policy.json` | `drafts/04-aws-iam.md` | Local lint tests; no AWS policy evaluation |
| 1 | Unreal | `unreal/Source/BlogProjects/BlogDoor.*` | `drafts/05-unreal-door.md` | UE 5.8 C++ editor module compiled; Blueprint/Play Mode not tested |
| 2 | Anthropic/Claude | `claude/review_case.py` | `drafts/06-claude-code-review.md` | Local regression tests; Claude review not performed |
| 2 | Unity | `unity/Assets/Scripts/LocalSave.cs` | `drafts/07-unity-json-save.md` | Unity editor file round-trip and corrupt-input check passed |
| 2 | NVIDIA | `nvidia/benchmark.py` | `drafts/08-nvidia-benchmark.md` | Input validation tests; hardware timings unavailable |
| 2 | AWS | `aws/template.json`, `template_check.py` | `drafts/09-aws-cloudformation.md` | Local JSON structure tests; official validator/deployment not run |
| 2 | Unreal | `unreal/Source/BlogProjects/BlogPauseController.*` | `drafts/10-unreal-pause-hud.md` | UE 5.8 C++ editor module compiled; UMG/Play Mode not tested |

## Reproduce local checks

From repository root, run:

```powershell
.\phi-worker\.venv\Scripts\python.exe -m unittest discover -s projects\blog-20261116 -p test_local_projects.py -v
.\phi-worker\.venv\Scripts\python.exe projects\blog-20261116\validate_drafts.py
.\phi-worker\.venv\Scripts\python.exe projects\blog-20261116\claude\checklist.py projects\blog-20261116\claude\sample.json
.\phi-worker\.venv\Scripts\python.exe projects\blog-20261116\aws\iam_review.py projects\blog-20261116\aws\policy.json
.\phi-worker\.venv\Scripts\python.exe projects\blog-20261116\aws\template_check.py projects\blog-20261116\aws\template.json
```

Unity can run `BlogProjectChecks.Run` in editor batch mode and open `Assets/Scenes/MovementDemo.unity` for manual Play Mode input. Unreal can build the `BlogProjectsEditor` target with the installed 5.8 engine, then wire the door and UMG assets described in its README. Hardware and engine Play Mode results should be added to the drafts only after they are observed.
