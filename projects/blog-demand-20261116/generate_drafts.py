"""Generate provisional Korean article drafts with the installed local Ollama model.

No cloud model, account action, or publication is performed. Generated text is
unverified until editorial and technical review.
"""

import argparse
import json
import pathlib
import re
import sys
import time
import urllib.request


ROOT = pathlib.Path(__file__).resolve().parents[2]
CALENDAR = ROOT / "docs/blog-demand-first-50-post-calendar-20261116.md"
OUTPUT = pathlib.Path(__file__).parent / "drafts"
sys.path.insert(0, str(ROOT / "phi-worker/blog_generator_app"))
from rule_checks import run_rule_checks


CHANNELS = (
    ("tistory", "티스토리", "Anthropic·Claude", "https://code.claude.com/docs/en/troubleshooting", "https://code.claude.com/docs/en/mcp"),
    ("unity", "블로그스팟", "Unity", "https://docs.unity3d.com/Manual/com.unity.inputsystem.html", "https://docs.unity3d.com/kr/2018.3/Manual/NullReferenceException.html"),
    ("nvidia", "블로그스팟", "NVIDIA·PyTorch", "https://pytorch.org/get-started/locally/", "https://docs.pytorch.org/docs/main/notes/cuda.html"),
    ("aws", "블로그스팟", "AWS", "https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/tracking-free-tier-usage.html", "https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/TroubleshootingInstancesConnecting.html"),
    ("unreal", "블로그스팟", "Unreal Engine", "https://dev.epicgames.com/documentation/en-us/unreal-engine/BlueprintAPI/Utilities/IsValid", "https://dev.epicgames.com/documentation/unreal-engine/packaging-your-project"),
)

FACTS = (
    (
        "Claude Code 공식 문서는 Windows 네이티브 설치를 지원한다. 실행 파일 경로와 PATH, claude doctor 진단을 안내한다. 설치 및 로그인 오류는 서로 다른 증상이다. Claude 모델은 이 PC의 메모리에 내려받아 실행하는 방식이 아니다.",
        "공식 문제 해결 문서는 /mcp 명령으로 MCP 서버 상태를 확인하고, 설정이 적용되지 않거나 서버가 로드되지 않을 때 구성 파일과 실행 환경을 조사하도록 안내한다. 서버 등록·실행·도구 표시를 별개로 확인한다.",
    ),
    (
        "Unity의 기존 Input Manager와 새 Input System은 프로젝트 설정에 따라 다르게 동작한다. Input Action은 활성화돼야 입력을 듣는다. PlayerInput과 UI Input Module은 입력 연결 대상이 서로 다르다. 에디터와 빌드는 입력 장치·설정이 다를 수 있다.",
        "NullReferenceException은 참조가 객체를 가리키지 않을 때 발생한다. 콘솔의 파일과 줄 번호, Inspector 필드, GetComponent 반환값, 씬 전환 뒤 객체 생명주기를 각각 확인한다. null 검사를 넣는 것만으로 누락된 참조의 원인이 항상 해결되는 것은 아니다.",
    ),
    (
        "PyTorch는 공식 설치 페이지에서 플랫폼과 가속기 구성을 선택하게 한다. torch.cuda.is_available()는 현재 Python 환경의 CUDA 사용 가능 여부를 확인한다. nvidia-smi는 NVIDIA GPU·드라이버 조회 도구이며 설치된 PyTorch 빌드와 동일하지 않다. 현재 PC에서 NVIDIA GPU가 확인되지 않았으므로 실측 결과를 쓰지 않는다.",
        "PyTorch는 memory_allocated()와 memory_reserved()를 구분한다. empty_cache()는 사용하지 않는 캐시를 해제하지만 텐서가 점유한 메모리를 해제하지 않는다. 배치 크기와 추론 그래프 생성 여부가 메모리 사용에 영향을 줄 수 있다. 현재 PC에서 NVIDIA GPU가 확인되지 않았으므로 실제 CUDA OOM 재현을 주장하지 않는다.",
    ),
    (
        "AWS Billing 공식 문서는 Free Tier 사용 현황과 비용 관리 화면을 구분해 안내한다. 계정의 무료 사용 자격과 각 서비스의 조건은 다르며, 자원과 사용량을 계정에서 직접 확인해야 한다. 이 원고에서는 AWS 리소스를 만들거나 변경하지 않는다. 비용 0원을 보장하지 않는다.",
        "AWS EC2 공식 문제 해결 문서는 connection timed out, Permission denied, 키 파일 권한, 사용자 이름, 보안 그룹, 인스턴스 상태 등을 서로 다른 원인으로 안내한다. 이 원고에서는 실제 EC2 인스턴스를 만들거나 SSH 연결에 성공했다고 쓰지 않는다.",
    ),
    (
        "Unreal의 Is Valid는 객체가 null이 아니고 사용 가능한지 확인한다. Blueprint의 Accessed None은 비어 있거나 사용할 수 없는 객체 참조를 읽을 때 나타날 수 있다. 참조 할당 시점, 생성 순서, Widget·Actor 생명주기를 구분한다. 현장 Play Mode 결과는 아직 확인하지 않았다.",
        "Unreal 공식 패키징 문서는 Output Log와 Message Log에서 오류·경고를 확인하도록 안내한다. 마지막 'Packaging Failed' 문구는 원인 자체가 아닐 수 있다. 첫 실제 오류와 대상 플랫폼·빌드 구성·플러그인·맵·에셋 문제를 구분한다. 실제 실패 사례를 재현하기 전에는 성공·실패 로그를 지어내지 않는다.",
    ),
)


def topics():
    rows = []
    for line in CALENDAR.read_text(encoding="utf-8").splitlines():
        if not re.match(r"^\| 11/(?:1[6-9]|20|2[3-7]) ", line):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) != 6:
            raise ValueError(f"expected date and five titles: {line}")
        for index, title in enumerate(cells[1:]):
            rows.append((cells[0], index, title))
    if len(rows) != 50:
        raise ValueError(f"expected 50 topics, got {len(rows)}")
    return rows


def prompt(date, index, title, retry_note=""):
    slug, platform, category, first, second = CHANNELS[index]
    source = first if date < "11/23" else second
    meta_rule = (
        "결론 뒤에 '## 게시 설정'을 두고 '메타 설명 / Meta description:' 150자 이내 한 문장과 "
        "'라벨 / Labels:' 쉼표로 구분한 관련 영어 라벨 3~5개를 적으세요."
        if platform == "블로그스팟" else
        "결론 뒤에 '메타 문장:' 150자 이내 한 문장과 '키워드:' 3~5개를 적으세요."
    )
    verified_facts = FACTS[index][0 if date < "11/23" else 1]
    return f"""한국어 기술 블로그 원고 초안을 작성하세요. 아래 '확인된 사실' 이외의 기술 전제는 단정하지 마세요. 실제 실행되지 않은 결과를 절대 주장하지 마세요.

주제: {title}
채널: {platform} / {category}
작성 후보일: 2026년 {date}
공식 확인 출처: {source}
확인된 사실: {verified_facts}
상태: 글쓰기 초안. 이 환경에서 이 주제의 오류 재현·해결·화면 확인은 아직 하지 않았습니다.

규칙:
- 제목은 독자가 검색하는 오류와 해결 의도를 드러내며, 기술적으로 참이어야 합니다.
- 편안한 존댓말(~해요)을 쓰고, 독자 질문에서 출발하세요. 과장된 검색 순위·수익 보장 문구와 이모지는 쓰지 마세요.
- 구조는 정확히 '## 서론', '## 본문 1. 개념', '## 본문 2. 실습', '## Q&A', '## 결론' 순서입니다.
- 서론+본문1+본문2에 한국어 1,700자 이상을 쓰세요. Q&A·결론·게시 설정을 제외하고도 1,500자 이상이어야 합니다.
- 본문1에서는 이 주제에 특유한 개념 4개를 ### 소제목으로 각각 4~6문장 설명하세요. 같은 일반론을 반복하지 마세요.
- 본문2는 오류 1개를 재현해 원인을 진단하고 고치는 실습 한 개입니다. ①~⑥의 여섯 단계로 작성하고, 입력·예상 출력·실패 시 확인점·재사용 산출물을 구체적으로 적으세요.
- 정확한 UI 경로가 확실할 때만 '상단 메뉴 → [옵션]' 형태로 적고, 불확실하면 메뉴를 추측하지 말고 버전에 따라 달라질 수 있다고 적으세요.
- '## Q&A' 아래에는 '### Q1.', '### Q2.', '### Q3.'만 쓰세요. 각 답변은 최소 5문장으로 이유·확인법·범위를 설명하세요.
- 같은 프로젝트의 다른 날짜 글과 겹치지 않게 이 제목의 문제만 다루세요.
- 명령·설정값은 동작이 확실할 때만 정확히 쓰세요. 암호·키·계정 정보를 공개하거나 과금형 리소스를 만들지 마세요.
- 절대 쓰지 말 내용: Claude Code 실행을 npx claude로 안내, Claude Code가 로컬 AI 모델을 메모리에 로드한다고 설명, 노드 설치가 네이티브 설치의 필수 조건이라고 단정, 보안 프로그램 비활성화 권고, 문제 확인 없이 관리자 권한 설치·무작정 재설치·폴더 삭제 권고.
- 실제 재현/실행하지 않았다면 '예상 결과' 또는 '게시 전 확인할 항목'이라고 명시하세요. 가짜 로그·성공 수치·화면 캡처를 만들지 마세요.
- 공식 출처 링크를 결론 뒤에 한 줄로 넣으세요. 문서가 그 주제의 모든 세부 설정을 보증한다고 확대하지 마세요.
- {meta_rule}
- 불필요한 긴 면책 문구 없이 독자가 해결 절차를 이해하도록 작성하세요.
{retry_note}

마크다운 원고만 출력하세요. 프롬프트 설명이나 자기 평가를 붙이지 마세요."""


def generate(model, request_text):
    payload = json.dumps({
        "model": model, "prompt": request_text, "stream": False, "think": False,
        "options": {"temperature": 0.35, "num_predict": 4200, "num_ctx": 8192},
        "keep_alive": "30m",
    }, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request("http://127.0.0.1:11434/api/generate", payload,
                                 {"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=900) as response:
        result = json.load(response)
    return result.get("response", "").strip(), result.get("eval_duration", 0) / 1e9


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="qwen3.5:9b")
    parser.add_argument("--limit", type=int, default=50)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    OUTPUT.mkdir(exist_ok=True)
    rows = topics()
    for number in range(args.start, min(args.start + args.limit, len(rows))):
        date, channel, title = rows[number]
        path = OUTPUT / f"{number+1:02d}-{date.replace('/', '')}-{CHANNELS[channel][0]}.md"
        if path.exists() and not args.force:
            print(f"SKIP {number+1:02d} {path.name}", flush=True)
            continue
        best = ""
        for attempt in range(2):
            note = "" if attempt == 0 else "이전 출력이 분량 또는 질문 개수 검사에 미달했습니다. 한국어 본문을 충분히 늘리고 Q&A를 정확히 3개로 맞추세요."
            article, duration = generate(args.model, prompt(date, channel, title, note))
            if not article:
                raise RuntimeError(f"empty model output for {path.name}")
            if not article.startswith("# "):
                article = f"# {title}\n\n" + article
            article = f"<!-- 로컬 모델 초벌. Codex 사실·실행 검토 전. 미발행. -->\n\n" + article
            report = run_rule_checks(article)
            best = article
            print(f"DRAFT {number+1:02d} attempt={attempt+1} score={report['score']} passed={report['passed']} seconds={duration:.1f}", flush=True)
            if report["passed"]:
                break
        path.write_text(best.rstrip() + "\n", encoding="utf-8")
        print(f"SAVED {path.name}", flush=True)
    print("GENERATION COMPLETE", flush=True)


if __name__ == "__main__":
    main()
