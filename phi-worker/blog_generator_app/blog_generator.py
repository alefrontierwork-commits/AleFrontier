# ============================================================
# 블로그 글 자동 생성기 - 메인 스크립트
# 방식: Claude CLI 우선, 실패 시 Codex CLI 대체 (subprocess) — API 키 불필요
# 흐름: 주제 입력 → 목차 생성 → 목차 검토 → 글 생성 → 품질 체크 → 저장
# ============================================================

import re
import json
import os
import datetime
import subprocess
import shutil
import sys
import tempfile
from pathlib import Path

# Windows에서 서브프로세스 콘솔 창 숨기기
_CREATE_NO_WINDOW = 0x08000000 if sys.platform == "win32" else 0

from tone_guide import (
    CATEGORIES,
    LANGUAGES,
    get_outline_prompt,
    get_outline_review_prompt,
    get_content_prompt,
    get_quality_check_prompt,
    get_meta_prompt,
)
from example_generator import generate_example_file

# ── 설정 ──────────────────────────────────────────────────
APP_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = APP_DIR / "output"      # 저장 폴더
MIN_CHARS   = 1500               # 최소 글자 수 (Q&A 제외, 한국어 기준)
# 영어는 한국어 분량에 맞춰 작성하되 별도 숫자 기준 없음 (measure_length가 minimum=None 반환)
MAX_RETRY   = 3                  # 최대 재시도 횟수
QUALITY_PASS_SCORE = 35          # 50점 만점 중 통과 기준


# ══════════════════════════════════════════════════════════
# AI CLI 호출
# ══════════════════════════════════════════════════════════

# 마지막 CLI 오류 메시지 — UI에서 get_last_cli_error()로 읽음
_last_cli_error: str = ""

def get_last_cli_error() -> str:
    """call_ai() 실패 시 설정된 마지막 오류 메시지 반환"""
    return _last_cli_error


def _iter_cli_binaries(*names: str, env_var: str | None = None):
    seen = set()
    override = os.environ.get(env_var or "")
    if override:
        override = override.strip().strip('"')
        if override and override not in seen:
            seen.add(override)
            yield override
    for name in names:
        roaming_npm = os.path.join(os.environ.get("APPDATA", ""), "npm", name)
        roaming_npm_exe = os.path.join(os.environ.get("APPDATA", ""), "npm", f"{name}.exe")
        roaming_npm_cmd = os.path.join(os.environ.get("APPDATA", ""), "npm", f"{name}.cmd")
        local_bin = os.path.join(os.environ.get("USERPROFILE", ""), ".local", "bin", name)
        # Windows에서는 확장자 없는 npm shim을 CreateProcess로 직접 실행하면
        # WinError 193이 발생할 수 있으므로 실제로 확인된 실행 경로만 사용한다.
        resolved = shutil.which(name)
        for candidate in (resolved,):
            if candidate and candidate not in seen:
                seen.add(candidate)
                yield candidate
        for candidate in (roaming_npm_exe, roaming_npm_cmd, local_bin):
            if candidate and os.path.exists(candidate) and candidate not in seen:
                seen.add(candidate)
                yield candidate


def _cli_command(exe: str, args: list[str]) -> list[str]:
    """Windows 배치형 CLI shim은 cmd.exe를 통해 실행한다."""
    if sys.platform == "win32" and Path(exe).suffix.lower() in (".cmd", ".bat"):
        comspec = os.environ.get("COMSPEC") or os.path.join(
            os.environ.get("SystemRoot", r"C:\Windows"), "System32", "cmd.exe"
        )
        return [comspec, "/d", "/s", "/c", subprocess.list2cmdline([exe, *args])]
    return [exe, *args]


def _summarize_cli_failures(label: str, failures: list[str], extra_hint: str = "") -> str:
    base = failures[-1] if failures else f"{label} CLI 실행 경로를 찾지 못했습니다."
    if extra_hint:
        return f"{base} {extra_hint}".strip()
    return base


def _write_debug_log(provider: str, returncode: int, stderr: str, stdout: str, prompt_preview: str) -> None:
    """CLI 호출 실패 시 logs/debug.log 에 원인 기록 (exe 환경에서도 확인 가능)"""
    try:
        log_dir = APP_DIR / "logs"
        log_dir.mkdir(exist_ok=True)
        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        lines = [
            f"\n[{ts}] {provider} CLI 호출 실패",
            f"  returncode : {returncode}",
            f"  stderr     : {stderr[:500] or '(없음)'}",
            f"  stdout     : {stdout[:500] or '(없음)'}",
            f"  prompt[0:200]: {prompt_preview}",
        ]
        with open(log_dir / "debug.log", "a", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
    except Exception:
        pass  # 로그 실패가 메인 흐름을 막지 않도록


def _legacy_call_claude(prompt: str) -> str:
    """Claude CLI를 먼저 호출하고 실패하면 빈 문자열을 반환."""
    clean_env = {k: v for k, v in os.environ.items()
                 if k not in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN",
                               "CLAUDE_API_KEY", "ANTHROPIC_BASE_URL")}
    # 파일 쓰기 등 도구 사용 금지 — 권한을 주면 글을 stdout 대신 파일로 저장해버림
    cmd_variants = [
        ["claude", "--print"],
        ["claude", "-p"],
    ]

    try:
        for cmd in cmd_variants:
            result = subprocess.run(
                cmd,
                input=prompt,
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=600,
                env=clean_env,
                creationflags=_CREATE_NO_WINDOW,
            )
            if result.returncode == 0 and result.stdout.strip():
                return result.stdout.strip()

        _write_debug_log("Claude", result.returncode, result.stderr or "", result.stdout or "", prompt[:200])
        return ""
    except (FileNotFoundError, subprocess.TimeoutExpired):
        _write_debug_log("Claude", -1, "Claude unavailable or timeout", "", prompt[:200])
        return ""


def _legacy_call_codex(prompt: str) -> str:
    """
    Codex CLI를 subprocess로 호출.
    사전 조건: 터미널에서 'codex.cmd' 명령어 사용 가능해야 함.
    """
    global _last_cli_error
    _last_cli_error = ""

    clean_env = os.environ.copy()

    output_path = Path(tempfile.gettempdir()) / f"blog_codex_{os.getpid()}.txt"
    # 프롬프트를 stdin으로 전달하고 최종 응답만 파일로 받음
    cmd_variants = [
        ["codex.cmd", "exec", "--skip-git-repo-check", "--color", "never", "-o", str(output_path), "-"],
        ["codex", "exec", "--skip-git-repo-check", "--color", "never", "-o", str(output_path), "-"],
    ]
    try:
        for cmd in cmd_variants:
            output_path.write_text("", encoding="utf-8")
            result = subprocess.run(
                cmd,
                input=prompt,           # 프롬프트를 stdin으로 전달
                capture_output=True,
                text=True,
                encoding="utf-8",
                timeout=600,
                env=clean_env,
                creationflags=_CREATE_NO_WINDOW,
            )
            response = output_path.read_text(encoding="utf-8", errors="ignore").strip()
            if result.returncode == 0 and response:
                return response

        # 모든 변형 실패 → 오류 메시지 추출 + 디버그 로그 기록
        stderr_msg = (result.stderr or "").strip()
        stdout_msg = (result.stdout or "").strip()

        _write_debug_log(
            provider="Codex",
            returncode=result.returncode,
            stderr=stderr_msg,
            stdout=stdout_msg,
            prompt_preview=prompt[:200],
        )

        # 로그인 만료 감지
        if "Not logged in" in stderr_msg or "Not logged in" in stdout_msg:
            _last_cli_error = "⚠️ Codex CLI 로그인이 만료됐습니다. 터미널에서 'codex login'을 실행해주세요."
        elif stderr_msg:
            _last_cli_error = f"⚠️ Codex CLI 오류: {stderr_msg[:300]}"
        elif stdout_msg:
            _last_cli_error = f"⚠️ Codex CLI 응답: {stdout_msg[:300]}"
        else:
            _last_cli_error = f"⚠️ Codex CLI 오류 (종료코드 {result.returncode})"

        print(_last_cli_error)
        return ""

    except FileNotFoundError:
        _last_cli_error = "❌ 'codex.cmd' 명령어를 찾을 수 없습니다. 터미널에서 'codex login'을 실행해주세요."
        _write_debug_log(provider="Codex", returncode=-1, stderr="FileNotFoundError: codex not found", stdout="", prompt_preview=prompt[:200])
        print(_last_cli_error)
        sys.exit(1)

    except subprocess.TimeoutExpired:
        _last_cli_error = "⚠️ 응답 시간 초과 (10분). 재시도합니다."
        _write_debug_log(provider="Codex", returncode=-1, stderr="TimeoutExpired", stdout="", prompt_preview=prompt[:200])
        print(_last_cli_error)
        return ""

    finally:
        try:
            output_path.unlink(missing_ok=True)
        except Exception:
            pass


def _legacy_call_ai(prompt: str) -> str:
    """Claude 우선, 실패하면 Codex로 대체."""
    global _last_cli_error
    _last_cli_error = ""

    response = call_claude(prompt)
    if response:
        return response

    _last_cli_error = "[알림] Claude CLI 응답 실패. Codex CLI로 대체 실행합니다."
    print(_last_cli_error)
    return call_codex(prompt)


# ══════════════════════════════════════════════════════════
# 유틸 함수
# ══════════════════════════════════════════════════════════

def call_claude(prompt: str) -> tuple[str, str]:
    clean_env = {k: v for k, v in os.environ.items()
                 if k not in ("ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN",
                               "CLAUDE_API_KEY", "ANTHROPIC_BASE_URL")}
    # 파일 쓰기 등 도구 사용 금지 — 권한을 주면 글을 stdout 대신 파일로 저장해버림
    arg_variants = [
        ["--print"],
        ["-p"],
    ]
    failures: list[str] = []

    for exe in _iter_cli_binaries("claude", "claude.cmd", "claude.exe", env_var="CLAUDE_CLI_PATH"):
        for args in arg_variants:
            try:
                result = subprocess.run(
                    _cli_command(exe, args),
                    input=prompt,
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    timeout=600,
                    env=clean_env,
                    creationflags=_CREATE_NO_WINDOW,
                )
            except FileNotFoundError:
                failures.append(f"{exe}: 파일을 찾지 못했습니다")
                continue
            except PermissionError:
                failures.append(f"{exe}: 실행 권한이 없습니다")
                continue
            except OSError as exc:
                failures.append(f"{exe}: 실행할 수 없습니다 ({exc})")
                continue
            except subprocess.TimeoutExpired:
                failures.append(f"{exe}: 응답 시간 초과")
                _write_debug_log("Claude", -1, "TimeoutExpired", "", prompt[:200])
                continue

            if result.returncode == 0 and result.stdout.strip():
                return result.stdout.strip(), ""

            stderr_msg = (result.stderr or "").strip()
            stdout_msg = (result.stdout or "").strip()
            msg = stderr_msg or stdout_msg or f"종료코드 {result.returncode}"
            failures.append(f"{exe}: {msg[:300]}")
            if "You've hit your session limit" in stdout_msg:
                _write_debug_log("Claude", result.returncode, stderr_msg, stdout_msg, prompt[:200])
                return "", f"Claude CLI 세션 한도 도달: {stdout_msg[:300]}"

    detail = _summarize_cli_failures("Claude", failures)
    _write_debug_log("Claude", -1, detail, "", prompt[:200])
    return "", detail


def call_codex(prompt: str) -> tuple[str, str]:
    clean_env = os.environ.copy()
    output_path = Path(tempfile.gettempdir()) / f"blog_codex_{os.getpid()}.txt"
    failures: list[str] = []

    try:
        for exe in _iter_cli_binaries("codex.cmd", "codex.exe", "codex", env_var="CODEX_CLI_PATH"):
            output_path.write_text("", encoding="utf-8")
            try:
                result = subprocess.run(
                    _cli_command(
                        exe,
                        ["exec", "--skip-git-repo-check", "--color", "never", "-o", str(output_path), "-"],
                    ),
                    input=prompt,
                    capture_output=True,
                    text=True,
                    encoding="utf-8",
                    timeout=600,
                    env=clean_env,
                    creationflags=_CREATE_NO_WINDOW,
                )
            except FileNotFoundError:
                failures.append(f"{exe}: 파일을 찾지 못했습니다")
                continue
            except PermissionError:
                failures.append(f"{exe}: 실행 권한이 없습니다")
                continue
            except OSError as exc:
                failures.append(f"{exe}: 실행할 수 없습니다 ({exc})")
                continue
            except subprocess.TimeoutExpired:
                failures.append(f"{exe}: 응답 시간 초과")
                _write_debug_log("Codex", -1, "TimeoutExpired", "", prompt[:200])
                continue

            response = output_path.read_text(encoding="utf-8", errors="ignore").strip()
            if result.returncode == 0 and response:
                return response, ""

            stderr_msg = (result.stderr or "").strip()
            stdout_msg = (result.stdout or "").strip()
            msg = stderr_msg or stdout_msg or f"종료코드 {result.returncode}"
            failures.append(f"{exe}: {msg[:300]}")
            if "Not logged in" in stderr_msg or "Not logged in" in stdout_msg:
                _write_debug_log("Codex", result.returncode, stderr_msg, stdout_msg, prompt[:200])
                return "", "Codex CLI 로그인이 필요합니다. 터미널에서 'codex login'을 실행해주세요."
    finally:
        try:
            output_path.unlink(missing_ok=True)
        except Exception:
            pass

    detail = _summarize_cli_failures(
        "Codex",
        failures,
        "가능하면 npm/global Codex CLI 또는 CODEX_CLI_PATH 설정을 확인해주세요.",
    )
    _write_debug_log("Codex", -1, detail, "", prompt[:200])
    return "", detail


def call_ai(prompt: str) -> str:
    global _last_cli_error
    _last_cli_error = ""

    response, claude_error = call_claude(prompt)
    if response:
        return response

    response, codex_error = call_codex(prompt)
    if response:
        if claude_error:
            print(f"[알림] Claude 실패 후 Codex로 대체 성공: {claude_error}")
        return response

    if claude_error and codex_error:
        _last_cli_error = f"Claude 실패: {claude_error} | Codex 실패: {codex_error}"
    else:
        _last_cli_error = claude_error or codex_error or "AI CLI 응답을 받지 못했습니다."
    print(_last_cli_error)
    return ""

def call_ai(prompt: str) -> str:
    global _last_cli_error
    _last_cli_error = ""

    response, claude_error = call_claude(prompt)
    if response:
        return response

    response, codex_error = call_codex(prompt)
    if response:
        if claude_error:
            print(f"[fallback] Claude failed, Codex succeeded: {claude_error}")
        return response

    if codex_error and "access is denied" in codex_error.lower():
        codex_error = "Codex CLI is installed but Windows is blocking execution (Access is denied)."
    elif codex_error and "codex" in codex_error.lower() and "executable not found" in codex_error.lower():
        codex_error = "Codex CLI executable was not found. Install a runnable npm/global Codex CLI or set CODEX_CLI_PATH."

    if claude_error and codex_error:
        _last_cli_error = f"Claude failed: {claude_error} | Codex failed: {codex_error}"
    else:
        _last_cli_error = claude_error or codex_error or "No AI CLI response received."
    print(_last_cli_error)
    return ""

def count_chars_without_qa(content: str) -> int:
    """Q&A 섹션 제외 글자 수 계산"""
    qa_pattern = re.compile(
        r'(Q&A|Q&amp;A|질문과 답변|자주 묻는 질문|FAQ|Frequently Asked Questions).*',
        re.DOTALL | re.IGNORECASE
    )
    content_without_qa = qa_pattern.split(content)[0]
    # 줄바꿈만 제거 (공백은 포함) — 한국어 1,500자 기준
    return len(content_without_qa.replace("\n", ""))


def measure_length(content: str, language: str = "한국어") -> tuple[int, int | None, str]:
    """
    언어별 분량 측정 — (측정값, 최소 기준, 단위) 반환.
    한국어: Q&A 제외 글자 수 (기준 1,500자) / 영어: Q&A 제외 단어 수 (별도 숫자 기준 없음 — minimum=None).
    """
    if language == "English":
        from rule_checks import count_words_without_qa
        return count_words_without_qa(content), None, "단어"
    return count_chars_without_qa(content), MIN_CHARS, "자"


def parse_quality_review(review_text: str) -> dict:
    """
    품질 검토 응답을 구조화된 dict로 파싱.
    우선순위: JSON 파싱 → 실패 시 정규식 fallback(구버전 텍스트 형식 호환).
    반환: {total, scores, comments, weak_sections(list), verdict}
    """
    empty = {"total": 0, "scores": {}, "comments": {},
             "weak_sections": [], "verdict": ""}
    if not review_text:
        return empty

    # 1) JSON 우선 — 코드펜스/앞뒤 텍스트가 있어도 { ... } 블록 추출
    m = re.search(r'\{.*\}', review_text, re.DOTALL)
    if m:
        try:
            data = json.loads(m.group(0))
            scores = data.get("scores", {}) or {}
            total = data.get("total")
            if total is None and scores:
                total = sum(int(v) for v in scores.values())
            weak = data.get("weak_sections", []) or []
            if isinstance(weak, str):
                weak = [weak]
            weak = [w for w in weak if w and w not in ("없음", "-")]
            return {
                "total": int(total or 0),
                "scores": scores,
                "comments": data.get("comments", {}) or {},
                "weak_sections": weak,
                "verdict": (data.get("verdict") or "").strip(),
            }
        except (ValueError, TypeError):
            pass  # JSON 파싱 실패 → 정규식 fallback

    # 2) 정규식 fallback (구버전 "총점: N / 50" 텍스트 형식)
    result = dict(empty)
    tm = re.search(r'총점[:\s]*(\d+)\s*/\s*50', review_text)
    if tm:
        result["total"] = int(tm.group(1))
    wm = re.search(r'재작성 필요 섹션[:\s]*(.+)', review_text)
    if wm:
        w = wm.group(1).strip()
        result["weak_sections"] = [] if w in ("없음", "-") else [w]
    return result


def extract_quality_score(review_text: str) -> int:
    """품질 검토 결과에서 총점 추출 (하위 호환용 래퍼)"""
    return parse_quality_review(review_text)["total"]


def extract_weak_sections(review_text: str) -> str:
    """재작성 필요 섹션 추출 (하위 호환용 래퍼, 문자열 반환)"""
    weak = parse_quality_review(review_text)["weak_sections"]
    return ", ".join(weak) if weak else "없음"


def save_files(
    category: str, topic: str, content: str, outline: str,
    platform: str = "티스토리",
    meta_info: dict = None,
    progress_callback=None,
    review_report: dict = None,
    language: str = "한국어",
) -> Path:
    """카테고리별 폴더에 글 저장 (플랫폼 구분) + 예제 Excel 생성"""
    def log(msg):
        if progress_callback:
            progress_callback(msg)
        print(msg)

    today = datetime.datetime.now().strftime("%Y%m%d_%H%M")
    safe_topic = re.sub(r'[\\/*?:"<>|]', "", topic)[:30]
    pt = {"네이버": "naver", "티스토리": "tistory", "블로그스팟": "blogspot",
          "워드프레스": "wordpress"}.get(platform, "common")
    if language == "English":
        pt += "_en"
    filename = f"{today}_{pt}_{safe_topic}"

    folder = OUTPUT_DIR / category / platform
    folder.mkdir(parents=True, exist_ok=True)

    (folder / f"{filename}.md").write_text(content, encoding="utf-8")
    (folder / f"{filename}.txt").write_text(content, encoding="utf-8")
    (folder / f"{filename}_목차.txt").write_text(outline, encoding="utf-8")

    # 메타 디스크립션 + 해시태그 저장
    if meta_info:
        meta_text = (
            f"[SEO 메타 디스크립션]\n{meta_info.get('meta', '')}\n\n"
            f"[해시태그]\n{meta_info.get('tags', '')}\n"
        )
        (folder / f"{filename}_meta.txt").write_text(meta_text, encoding="utf-8")
        log(f"✅  메타 파일 저장: {filename}_meta.txt")

    # 검수 리포트 저장 (규칙 검사 + LLM 점수)
    if review_report:
        (folder / f"{filename}_review.json").write_text(
            json.dumps(review_report, ensure_ascii=False, indent=2),
            encoding="utf-8",
        )
        log(f"✅  검수 리포트 저장: {filename}_review.json")

    md_path = folder / f"{filename}.md"
    log(f"\n✅ 글 저장 완료: {md_path}")

    # 예제 Excel 생성
    log("📊  예제 Excel 생성 중...")
    try:
        xlsx_path = generate_example_file(
            content=content,
            category=category,
            topic=topic,
            save_dir=folder,
            filename_stem=filename,
        )
        if xlsx_path:
            log(f"✅  예제 Excel 저장: {xlsx_path.name}")
        else:
            log("⚠️  예제 추출 실패 (Excel 미생성)")
    except Exception as e:
        log(f"⚠️  Excel 생성 오류: {e}")

    return md_path


def save_log(category: str, topic: str, chars: int, score: int, success: bool, file_path: str, platform: str = "티스토리", language: str = "한국어", review_saved: bool = None, registered: bool = None):
    """생성 로그 저장

    review_saved: review.json이 실제로 디스크에 있는지 확인한 결과 (None = 미확인, 예: 생성 자체 실패)
    registered: 중복 DB(add_generated_title)에 실제로 등록됐는지 여부
    이 둘을 로그에 남겨두면 나중에 디스크를 다시 훑지 않고도 로그만 읽어서
    FILE_LOST/GEN_FAILED와 같은 유형을 바로 구별할 수 있다.
    """
    log_dir = APP_DIR / "logs"
    log_dir.mkdir(exist_ok=True)

    today = datetime.datetime.now().strftime("%Y-%m-%d")
    log_path = log_dir / f"{today}.json"

    logs = []
    if log_path.exists():
        with open(log_path, "r", encoding="utf-8") as f:
            logs = json.load(f)

    logs.append({
        "timestamp": datetime.datetime.now().isoformat(),
        "category": category,
        "topic": topic,
        "platform": platform,
        "language": language,
        "chars": chars,
        "quality_score": score,
        "success": success,
        "file": str(file_path),
        "review_saved": review_saved,
        "registered": registered,
    })

    with open(log_path, "w", encoding="utf-8") as f:
        json.dump(logs, f, ensure_ascii=False, indent=2)


# ══════════════════════════════════════════════════════════
# 핵심 생성 흐름
# ══════════════════════════════════════════════════════════

def generate_outline(category: str, topic: str, platform: str = "티스토리", language: str = "한국어",
                     level: str = "중급") -> str:
    """1단계: 목차 생성"""
    print("\n📋 목차 생성 중...")
    outline = call_ai(get_outline_prompt(category, topic, platform, language, level))
    print("   목차 생성 완료")
    return outline


def review_outline(category: str, topic: str, outline: str, platform: str = "티스토리",
                   language: str = "한국어", level: str = "중급") -> bool:
    """2단계: 목차 주제 일치 검토"""
    print("🔍 목차 검토 중...")
    review = call_ai(get_outline_review_prompt(category, topic, outline, platform, language, level))
    is_ok = "적합" in review and "수정 필요" not in review
    print(f"   판정: {'✅ 적합' if is_ok else '⚠️ 수정 필요'}")
    return is_ok


def generate_content(category: str, topic: str, outline: str, platform: str = "티스토리",
                     language: str = "한국어", level: str = "중급") -> str:
    """3단계: 본문 생성"""
    print("\n✍️  글 생성 중... (1~2분 소요)")
    return call_ai(get_content_prompt(category, topic, outline, platform, language, level))


def generate_meta_info(category: str, topic: str, content: str, platform: str = "티스토리", language: str = "한국어") -> dict:
    """5단계: SEO 메타 디스크립션 + 해시태그 10개 생성"""
    print("\n🏷️  메타 디스크립션 & 해시태그 생성 중...")
    response = call_ai(get_meta_prompt(category, topic, content, platform, language))

    meta = ""
    tags = ""

    for line in response.splitlines():
        line = line.strip()
        if line.startswith("META:"):
            meta = line[5:].strip()
        elif line.startswith("TAGS:"):
            tags = line[5:].strip()

    print(f"   메타({len(meta)}자): {meta[:60]}...")
    print(f"   태그: {tags}")
    return {"meta": meta, "tags": tags}


def check_quality(category: str, topic: str, content: str, platform: str = "티스토리",
                  language: str = "한국어", level: str = "중급") -> tuple[int, str]:
    """4단계: 품질 체크 — (총점, 원본 응답) 반환 (하위 호환 시그니처 유지)"""
    print("\n🧪 품질 검사 중...")
    review = call_ai(get_quality_check_prompt(category, topic, content, platform, language, level))
    parsed = parse_quality_review(review)
    weak = ", ".join(parsed["weak_sections"]) if parsed["weak_sections"] else "없음"
    print(f"   총점: {parsed['total']}/50점  |  재작성 필요: {weak}")
    return parsed["total"], review


def build_review_report(category: str, topic: str, content: str,
                        platform: str = "티스토리", language: str = "한국어",
                        level: str = "중급") -> dict:
    """
    규칙 검사(LLM 없음) + LLM 품질 검사를 하나의 구조화된 리포트로 결합.
    반환 dict는 그대로 JSON 저장 가능.
    """
    from rule_checks import run_rule_checks
    from platform_validators import validate_platform

    rule = run_rule_checks(content, min_chars=MIN_CHARS, language=language)
    review_raw = call_ai(get_quality_check_prompt(category, topic, content, platform, language, level))
    llm = parse_quality_review(review_raw)
    platform_validation = validate_platform(
        platform,
        content,
        meta="",
        tags="",
        language=language,
    )

    return {
        "timestamp": datetime.datetime.now().isoformat(),
        "category": category,
        "topic": topic,
        "platform": platform,
        "language": language,
        "content_level": level,
        "rule_check": rule,                       # {passed, score, checks, issues}
        "llm_score": llm["total"],                # 0~50
        "llm_scores": llm["scores"],
        "llm_comments": llm["comments"],
        "weak_sections": llm["weak_sections"],
        "verdict": llm["verdict"],
        "platform_validation": platform_validation,
        "pass": (
            rule["passed"]
            and llm["total"] >= QUALITY_PASS_SCORE
            and platform_validation["verdict"] != "BLOCK"
        ),
    }


def revise_and_recheck(category: str, topic: str, content: str, outline: str,
                       report: dict, platform: str = "티스토리",
                       language: str = "한국어", level: str = "중급") -> tuple[str, dict]:
    """
    재검수 루프: 약한 섹션을 타깃 수정 → 재채점 → 더 높은 쪽 채택.
    반환: (채택된 글, 채택된 리포트)
    """
    from tone_guide import get_revise_prompt

    weak = report.get("weak_sections", [])
    rule_issues = report.get("rule_check", {}).get("issues", [])
    if not weak and not rule_issues:
        return content, report  # 고칠 것 없음

    print(f"\n🔧 재검수 수정 중... (약점: {', '.join(weak) or '규칙 위반'})")
    revised = call_ai(
        get_revise_prompt(category, topic, content, outline, weak, rule_issues, platform, language, level)
    )
    if not revised:
        return content, report  # 수정 실패 → 원본 유지

    new_report = build_review_report(category, topic, revised, platform, language, level)
    before, after = report["llm_score"], new_report["llm_score"]
    print(f"   수정 전 {before}/50 → 수정 후 {after}/50")

    # 규칙 통과 여부까지 감안해 더 나은 쪽 채택
    def rank(r):
        return (r["rule_check"]["passed"], r["llm_score"])
    if rank(new_report) >= rank(report):
        return revised, new_report
    return content, report


# ══════════════════════════════════════════════════════════
# 메인 실행 함수
# ══════════════════════════════════════════════════════════

def run(category_num: int = None, topic: str = None, language: str = "한국어", platform: str = "티스토리", auto_topic: bool = False):
    """블로그 글 생성 메인 함수"""
    # 배선 결함 #1 수정: platform이 run()에 없어서 아래 모든 호출이
    # 기본값("티스토리")으로만 동작하던 문제. 이제 인자로 받아 전부 전달한다.
    # auto_topic=True면 수동 입력 대신 topic_generator의 주제 풀에서 자동으로 하나 꺼낸다.
    # 풀이 비면 그 자리에서 AI로 새로 채운다 — duplicate_checker.is_duplicate 기반으로 이미 게시·생성된 제목과 겹치지 않는다.

    print("\n" + "=" * 50)
    print("  블로그 글 자동 생성기  (Claude CLI → Codex fallback)")
    print("=" * 50)
    print(f"  작성 언어: {language}")

    # ── 카테고리 선택 ──
    if category_num is None:
        print("\n카테고리를 선택하세요:")
        for num, name in CATEGORIES.items():
            print(f"  {num:2d}. {name}")
        while True:
            try:
                category_num = int(input("\n번호 입력: "))
                if category_num in CATEGORIES:
                    break
                print("  ❌ 1~11 사이 숫자를 입력해주세요")
            except ValueError:
                print("  ❌ 숫자를 입력해주세요")

    category = CATEGORIES[category_num]

    # ── 주제 입력 ──
    if topic is None and auto_topic:
        print(f"\n카테고리: {category} / 플랫폼: {platform}")
        from topic_generator import get_next_topic, refresh_topic_pool
        topic = get_next_topic(category, platform)
        if not topic:
            print("  주제 풀이 비어있어 AI로 새 주제를 생성합니다 (이전 게시·생성 제목과 중복 자동 제외)...")
            refresh_topic_pool(categories=[category], platforms=[platform], topics_per_category=10)
            topic = get_next_topic(category, platform)
        if not topic:
            print("❌ 자동 주제 생성에 실패했습니다 (AI 응답 없음). 수동으로 입력해주세요.")
            topic = input("세부 주제를 입력하세요: ").strip()
            if not topic:
                print("❌ 주제를 입력해주세요")
                return
        else:
            print(f"  ✅ 자동 선택된 주제: {topic}")

    if topic is None:
        print(f"\n카테고리: {category}")
        topic = input("세부 주제를 입력하세요: ").strip()
        if not topic:
            print("❌ 주제를 입력해주세요")
            return

    print(f"\n🚀 생성 시작: [{category}] {topic}")

    # ── 목차 생성 & 검토 ──
    outline = generate_outline(category, topic, platform=platform, language=language)
    if not outline:
        print("❌ 목차 생성 실패")
        return

    is_ok = review_outline(category, topic, outline, platform=platform, language=language)
    if not is_ok:
        print("   목차 재생성 중...")
        outline = generate_outline(category, topic, platform=platform, language=language)

    print("\n── 확정 목차 " + "─" * 36)
    print(outline)
    print("─" * 50)

    # ── 본문 생성 & 품질 체크 ──
    content = ""
    report = None

    for attempt in range(1, MAX_RETRY + 1):
        print(f"\n[{attempt}/{MAX_RETRY} 시도]")

        content = generate_content(category, topic, outline, platform=platform, language=language)
        if not content:
            print("  ⚠️ 글 생성 실패, 재시도...")
            continue

        # 분량 체크 (규칙 — LLM 호출 전 값싼 선검사)
        length, minimum, unit = measure_length(content, language)
        if minimum is None:
            print(f"   분량: {length:,}{unit} (한국어 {MIN_CHARS:,}자 분량 기준에 맞춰 작성 — 별도 숫자 기준 없음)")
        else:
            print(f"   분량: {length:,}{unit} (기준: {minimum:,}{unit})")
            if length < minimum:
                print(f"   ⚠️ 분량 부족 — 재생성")
                continue

        # 규칙 검사 + LLM 품질 검사 결합 리포트
        report = build_review_report(category, topic, content, platform=platform, language=language)
        from rule_checks import format_report
        print("   " + format_report(report["rule_check"]).replace("\n", "\n   "))
        print(f"   LLM 품질: {report['llm_score']}/50")

        if report["pass"]:
            print(f"\n✅ 품질 통과!")
            break
        print(f"   ⚠️ 품질 미달 — 재검수 수정 시도")

    # ── 재검수 루프: 약점 타깃 수정 후 재채점 ──
    if content and report and not report["pass"]:
        content, report = revise_and_recheck(category, topic, content, outline, report,
                                             platform=platform, language=language)

    final_score = report["llm_score"] if report else 0

    # ── 메타 생성 ──
    meta_info = {}
    if content:
        meta_info = generate_meta_info(category, topic, content, platform=platform, language=language)
        # Re-run platform checks with the actual generated metadata and tags.
        from platform_validators import validate_platform
        report["platform_validation"] = validate_platform(
            platform,
            content,
            meta=meta_info.get("meta", ""),
            tags=meta_info.get("tags", ""),
            language=language,
        )
        report["pass"] = (
            report["rule_check"]["passed"]
            and report["llm_score"] >= QUALITY_PASS_SCORE
            and report["platform_validation"]["verdict"] != "BLOCK"
        )

    # ── 저장 ──
    if content:
        file_path = save_files(category, topic, content, outline,
                               meta_info=meta_info, review_report=report,
                               platform=platform, language=language)
        chars = count_chars_without_qa(content)
        passed = bool(report and report["pass"])

        # 배선 결함 #6 수정: 통과 여부·review 저장 여부를 확인하지 않고
        # 무조건 DB에 등록하던 문제. 이제 아래 세 조건을 전부 만족할 때만 등록한다.
        #   1) 품질 판정 통과 (passed)
        #   2) review.json이 실제로 디스크에 저장됐는지 확인 (file_path 옆 _review.json 존재)
        review_saved = False
        if file_path:
            review_path = Path(str(file_path).rsplit(".", 1)[0] + "_review.json")
            review_saved = review_path.exists()
            print(f"   review_saved: {review_saved} ({review_path.name})")

        registered = False
        if passed and review_saved:
            from duplicate_checker import add_generated_title
            add_generated_title(topic)
            registered = True
        else:
            print(f"   ⚠️ 중복 DB 등록 건너뜀 (통과={passed}, review 저장={review_saved})")

        # review_saved/registered를 로그에 함께 기록 — 나중에 디스크 다시 훑지 않고도
        # 로그만 읽어서 이상 유형을 바로 판별할 수 있다.
        save_log(category, topic, chars, final_score, passed, str(file_path),
                 platform=platform, language=language,
                 review_saved=review_saved, registered=registered)
    else:
        print("\n❌ 글 생성 최종 실패")
        save_log(category, topic, 0, 0, False, "", platform=platform, language=language,
                 review_saved=False, registered=False)
        return

    print("\n🎉 완료!")
    return content


# ══════════════════════════════════════════════════════════
# 직접 실행
# ══════════════════════════════════════════════════════════

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(
        description="블로그 글 자동 생성기",
        formatter_class=argparse.RawTextHelpFormatter,
        epilog="\n".join([f"  {n}. {name}" for n, name in CATEGORIES.items()])
    )
    parser.add_argument("-c", "--category", type=int, choices=CATEGORIES.keys(),
                        metavar="1-13", help="카테고리 번호 (1~13)")
    parser.add_argument("-t", "--topic", type=str, help="세부 주제")
    parser.add_argument("-l", "--lang", type=str, default="한국어",
                        choices=["한국어", "English", "ko", "en"],
                        help="작성 언어 (기본: 한국어, en/English 지정 시 영어 글 생성)")

    parser.add_argument("-p", "--platform", type=str, default="티스토리",
                        choices=["네이버", "티스토리", "블로그스팟", "워드프레스"],
                        help="게시 플랫폼 (기본: 티스토리)")

    parser.add_argument("--auto", action="store_true",
                        help="주제를 수동 입력하지 않고 자동으로 선택 (이전 게시·생성 제목과 자동 중복 제외)")

    args = parser.parse_args()
    language = {"ko": "한국어", "en": "English"}.get(args.lang, args.lang)

    # 인수 없으면 대화형 모드, 있으면 바로 실행
    run(category_num=args.category, topic=args.topic, language=language, platform=args.platform, auto_topic=args.auto)
