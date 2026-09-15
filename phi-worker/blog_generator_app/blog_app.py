# ============================================================
# 블로그 글 자동 생성기 — GUI 앱
# 실행: python blog_app.py
# ============================================================

import os
import re
import subprocess
import sys
import threading
import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
from pathlib import Path
import datetime

# 콘솔 없는(windowed) exe에서는 stdout/stderr가 시스템 기본 코드페이지(cp949)로
# 잡혀 이모지 print()가 깨진다 — 모든 print()가 여길 거치므로 여기서 한 번만 고침.
for _stream in (sys.stdout, sys.stderr):
    if _stream is not None and hasattr(_stream, "reconfigure"):
        try:
            _stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass

from blog_generator import (
    CATEGORIES,
    generate_outline,
    review_outline,
    generate_content,
    generate_meta_info,
    check_quality,
    build_review_report,
    revise_and_recheck,
    count_chars_without_qa,
    measure_length,
    save_files,
    save_log,
    get_last_cli_error,
    MIN_CHARS,
    QUALITY_PASS_SCORE,
    MAX_RETRY,
    OUTPUT_DIR,
)
from tone_guide import PLATFORMS, LANGUAGES
from content_strategy import CONTENT_LEVELS, LEVEL_NAMES
from duplicate_checker import (
    check_duplicate,
    update_blog_db,
    load_db,
    save_db,
    add_title_manually,
    add_generated_title,
    get_all_titles,
    SIMILARITY_THRESHOLD,
)
from topic_generator import (
    refresh_topic_pool,
    get_pool_status,
    get_next_topic,
    load_pool,
    remove_topic,
    fetch_google_trends,
    PLATFORM_TOPIC_RULES,
)

def PLATFORM_TOPIC_RULES_STR(platform: str) -> str:
    return PLATFORM_TOPIC_RULES.get(platform, "")
from blog_stats import (
    load_stats, save_stats, save_settings, get_settings,
    parse_naver_text, save_naver_manual,
    save_tistory_manual, save_blogspot_manual,
    fetch_tistory_top, fetch_blogspot_top,
    get_combined_top,
)
from notion_sync import (
    load_token,
    validate_token,
    sync_post_to_notion,
)

# ── 색상 팔레트 ───────────────────────────────────────────
BG      = "#1e1e2e"
BG2     = "#2a2a3d"
ACCENT  = "#7c6af7"
ACCENT2 = "#5a52c9"
SUCCESS = "#4caf7d"
WARNING = "#f0a500"
DANGER  = "#f25f5c"
FG      = "#e0e0f0"
FG2     = "#9090b0"
BORDER  = "#3a3a5a"

# 기본 블로그 4개
DEFAULT_BLOGS = {
    "네이버": "",
    "티스토리": "",
    "블로그스팟": "",
    "애드센스(블로그스팟)": "",
}


class BlogApp(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.standalone = isinstance(self.master, (tk.Tk, tk.Toplevel))
        if self.standalone:
            self.master.title("블로그 글 자동 생성기")
            self.master.geometry("1000x720")
            self.master.resizable(True, True)
            self.master.minsize(900, 620)
        self.configure(bg=BG)

        self.selected_category = tk.IntVar(value=0)
        self.topic_var    = tk.StringVar()
        self.platform_var = tk.StringVar(value="티스토리")
        self.language_var = tk.StringVar(value="한글+English 병렬")
        self.level_var = tk.StringVar(value="중급")
        self.status_var   = tk.StringVar(value="카테고리와 주제를 선택하고 생성 버튼을 눌러주세요.")
        self.is_running   = False

        # 마지막 생성 글 정보 (노션 연동용)
        self.last_post = {"title": "", "category": "", "path": "", "platform": ""}

        self._build_ui()

    # ══════════════════════════════════════════════════════
    # UI 구성
    # ══════════════════════════════════════════════════════

    def _build_ui(self):
        # 헤더
        header = tk.Frame(self, bg=BG2, pady=14)
        header.pack(fill="x")
        tk.Label(header, text="✦  블로그 글 자동 생성기",
                 font=("Malgun Gothic", 17, "bold"), bg=BG2, fg=ACCENT).pack()
        tk.Label(header, text="Claude 우선 · Codex 대체  |  카테고리 11종  |  중복 방지  |  1,500자 보장",
                 font=("Malgun Gothic", 9), bg=BG2, fg=FG2).pack(pady=(2, 0))

        # 메인
        main = tk.Frame(self, bg=BG)
        main.pack(fill="both", expand=True, padx=20, pady=14)
        main.columnconfigure(0, weight=1)
        main.columnconfigure(1, weight=3)
        main.rowconfigure(1, weight=1)

        # 왼쪽: 카테고리 (창이 낮아지면 스크롤)
        left = tk.Frame(main, bg=BG2)
        left.grid(row=0, column=0, rowspan=2, sticky="nsew", padx=(0, 12))
        tk.Label(left, text="카테고리",
                 font=("Malgun Gothic", 11, "bold"), bg=BG2, fg=FG, pady=12
                 ).pack(fill="x", padx=16)
        tk.Frame(left, bg=BORDER, height=1).pack(fill="x", padx=8)

        cat_canvas = tk.Canvas(left, bg=BG2, highlightthickness=0)
        cat_scroll = ttk.Scrollbar(left, orient="vertical", command=cat_canvas.yview)
        cat_list = tk.Frame(cat_canvas, bg=BG2)
        cat_list.bind("<Configure>", lambda e: cat_canvas.configure(scrollregion=cat_canvas.bbox("all")))
        cat_canvas.create_window((0, 0), window=cat_list, anchor="nw")
        cat_canvas.configure(yscrollcommand=cat_scroll.set)
        cat_canvas.pack(side="left", fill="both", expand=True)
        cat_scroll.pack(side="right", fill="y")

        def _cat_wheel(event):
            cat_canvas.yview_scroll(-1 if event.delta > 0 else 1, "units")

        for num, name in CATEGORIES.items():
            tk.Radiobutton(
                cat_list, text=f"  {num:02d}.  {name}",
                variable=self.selected_category, value=num,
                font=("Malgun Gothic", 10),
                bg=BG2, fg=FG,
                activebackground=ACCENT, activeforeground="white",
                selectcolor=ACCENT2,
                indicatoron=False, relief="flat", bd=0,
                padx=16, pady=7, anchor="w", cursor="hand2",
            ).pack(fill="x", padx=8, pady=2)

        # 라디오버튼이 캔버스 전체를 덮으므로, 캔버스 자체의 <Enter>는 거의 안 일어난다 —
        # 목록과 그 자식 위젯 전부에 휠 스크롤을 직접 바인딩해야 실제로 동작한다.
        self.after_idle(lambda: self._bind_wheel_recursive(cat_list, _cat_wheel))

        # 오른쪽 상단: 주제 입력
        right_top = tk.Frame(main, bg=BG2)
        right_top.grid(row=0, column=1, sticky="ew", pady=(0, 12))
        tk.Label(right_top, text="세부 주제",
                 font=("Malgun Gothic", 11, "bold"), bg=BG2, fg=FG
                 ).pack(anchor="w", padx=16, pady=(14, 4))

        topic_row = tk.Frame(right_top, bg=BG2)
        topic_row.pack(fill="x", padx=16, pady=(0, 14))

        self.gen_btn = self._btn(topic_row, "▶  글 생성", ACCENT, self._on_generate)
        self.gen_btn.pack(side="right")
        self._btn(topic_row, "🔍 중복 확인", WARNING, self._on_check_dup).pack(side="right", padx=(0, 6))
        self._btn(topic_row, "🎲 자동 주제", SUCCESS,  self._on_auto_topic).pack(side="right", padx=(0, 6))

        self.topic_entry = tk.Entry(
            topic_row, textvariable=self.topic_var,
            font=("Malgun Gothic", 11),
            bg="#2e2e45", fg=FG, insertbackground=ACCENT,
            relief="flat", bd=0,
        )
        self.topic_entry.pack(side="left", fill="x", expand=True, ipady=8, padx=(0, 8))
        self.topic_entry.bind("<Return>", lambda e: self._on_generate())

        # 플랫폼 선택 행
        platform_row = tk.Frame(right_top, bg=BG2)
        platform_row.pack(fill="x", padx=16, pady=(0, 10))
        tk.Label(platform_row, text="플랫폼:",
                 font=("Malgun Gothic", 9), bg=BG2, fg=FG2).pack(side="left", padx=(0, 8))

        platform_colors = {"네이버": "#03c75a", "티스토리": "#ff6600", "블로그스팟": "#4285f4",
                           "워드프레스": "#21759b"}
        for p in PLATFORMS:
            color = platform_colors.get(p, ACCENT)
            rb = tk.Radiobutton(
                platform_row, text=p,
                variable=self.platform_var, value=p,
                font=("Malgun Gothic", 10, "bold"),
                bg=BG2, fg=FG,
                activebackground=BG2, activeforeground=color,
                selectcolor=BG2,
                indicatoron=True,
                relief="flat", bd=0,
                padx=8, pady=4,
                cursor="hand2",
            )
            rb.pack(side="left", padx=2)

        platform_desc = {
            "네이버": "구어체·해시태그·공감 유도",
            "티스토리": "구글 SEO·H2/H3 구조·기술적 정확성",
            "블로그스팟": "AdSense 친화·영문 키워드 병기·FAQ 구조",
            "워드프레스": "소유 자산·시리즈 내부 링크·구독 유도",
        }
        self.platform_desc_var = tk.StringVar(value=platform_desc.get("티스토리", ""))
        self.platform_var.trace_add("write", lambda *_: self.platform_desc_var.set(
            platform_desc.get(self.platform_var.get(), "")
        ))
        tk.Label(platform_row, textvariable=self.platform_desc_var,
                 font=("Malgun Gothic", 8), bg=BG2, fg=FG2).pack(side="left", padx=(12, 0))

        # 언어 선택 행
        lang_row = tk.Frame(right_top, bg=BG2)
        lang_row.pack(fill="x", padx=16, pady=(0, 10))
        tk.Label(lang_row, text="언어:",
                 font=("Malgun Gothic", 9), bg=BG2, fg=FG2).pack(side="left", padx=(0, 8))
        for lang in LANGUAGES:
            tk.Radiobutton(
                lang_row, text=lang,
                variable=self.language_var, value=lang,
                font=("Malgun Gothic", 10, "bold"),
                bg=BG2, fg=FG,
                activebackground=BG2, activeforeground=ACCENT,
                selectcolor=BG2,
                indicatoron=True,
                relief="flat", bd=0,
                padx=8, pady=4,
                cursor="hand2",
            ).pack(side="left", padx=2)
        lang_desc = {
            "한국어": "1,500자 기준 · 한국어 존댓말",
            "English": "한글 기준 분량에 맞춰 작성 · 자연스러운 영어",
        }
        self.lang_desc_var = tk.StringVar(value=lang_desc.get("한국어", ""))
        self.language_var.trace_add("write", lambda *_: self.lang_desc_var.set(
            lang_desc.get(self.language_var.get(), "")
        ))
        tk.Label(lang_row, textvariable=self.lang_desc_var,
                 font=("Malgun Gothic", 8), bg=BG2, fg=FG2).pack(side="left", padx=(12, 0))

        # 난이도 선택 행
        level_row = tk.Frame(right_top, bg=BG2)
        level_row.pack(fill="x", padx=16, pady=(0, 14))
        tk.Label(level_row, text="난이도:",
                 font=("Malgun Gothic", 9), bg=BG2, fg=FG2).pack(side="left", padx=(0, 8))
        for lvl in LEVEL_NAMES:
            tk.Radiobutton(
                level_row, text=lvl,
                variable=self.level_var, value=lvl,
                font=("Malgun Gothic", 10, "bold"),
                bg=BG2, fg=FG,
                activebackground=BG2, activeforeground=ACCENT,
                selectcolor=BG2,
                indicatoron=True,
                relief="flat", bd=0,
                padx=8, pady=4,
                cursor="hand2",
            ).pack(side="left", padx=2)
        self.level_desc_var = tk.StringVar(value=CONTENT_LEVELS.get("중급", {}).get("label", ""))
        self.level_var.trace_add("write", lambda *_: self.level_desc_var.set(
            CONTENT_LEVELS.get(self.level_var.get(), {}).get("label", "")
        ))
        tk.Label(level_row, textvariable=self.level_desc_var,
                 font=("Malgun Gothic", 8), bg=BG2, fg=FG2).pack(side="left", padx=(12, 0))

        # 오른쪽 하단: 탭 (진행상황 / 생성된 글 / 중복 체크 / 블로그 관리)
        right_bottom = tk.Frame(main, bg=BG2)
        right_bottom.grid(row=1, column=1, sticky="nsew")

        style = ttk.Style()
        style.theme_use("default")
        style.configure("TNotebook", background=BG2, borderwidth=0)
        style.configure("TNotebook.Tab", background=BG, foreground=FG2,
                        font=("Malgun Gothic", 9), padding=[12, 6])
        style.map("TNotebook.Tab",
                  background=[("selected", BG2)],
                  foreground=[("selected", ACCENT)])

        self.notebook = ttk.Notebook(right_bottom)
        self.notebook.pack(fill="both", expand=True, padx=12, pady=12)

        self._build_tab_log()
        self._build_tab_result()
        self._build_tab_topics()
        self._build_tab_dupcheck()
        self._build_tab_blogs()
        self._build_tab_stats()

        # 상태바
        bar = tk.Frame(self, bg=BG2, pady=6)
        bar.pack(fill="x", side="bottom")
        self.progress = ttk.Progressbar(bar, mode="indeterminate", length=180)
        self.progress.pack(side="left", padx=16)
        tk.Label(bar, textvariable=self.status_var,
                 font=("Malgun Gothic", 9), bg=BG2, fg=FG2).pack(side="left", padx=8)

    # ── 탭: 진행 상황 ────────────────────────────────────
    def _build_tab_log(self):
        frame = tk.Frame(self.notebook, bg=BG2)
        self.notebook.add(frame, text="  진행 상황  ")
        self.log_box = self._make_log(frame)

    # ── 탭: 생성된 글 ────────────────────────────────────
    def _build_tab_result(self):
        frame = self._scroll_tab("  생성된 글  ")

        # 노션 연동 버튼 행
        notion_row = tk.Frame(frame, bg=BG2)
        notion_row.pack(fill="x", padx=12, pady=(8, 0))
        self.notion_btn = self._btn(
            notion_row, "📋  노션 연동", "#4a9eff", self._sync_to_notion
        )
        self.notion_btn.pack(side="right", padx=(0, 4))
        self._btn(notion_row, "📂  폴더 열기", FG2, self._open_output_folder).pack(side="right", padx=(0, 4))
        self.notion_status_var = tk.StringVar(value="")
        tk.Label(notion_row, textvariable=self.notion_status_var,
                 font=("Malgun Gothic", 9), bg=BG2, fg=FG2).pack(side="right", padx=8)

        self.result_box = scrolledtext.ScrolledText(
            frame, font=("Malgun Gothic", 10),
            bg="#18182a", fg=FG, insertbackground=ACCENT,
            relief="flat", bd=0, wrap="word", height=20,
        )
        self.result_box.pack(fill="both", expand=True)

        # ── 메타 디스크립션 박스 ──────────────────────────
        tk.Frame(frame, bg=BORDER, height=1).pack(fill="x", padx=8, pady=(6, 0))

        meta_header = tk.Frame(frame, bg=BG2)
        meta_header.pack(fill="x", padx=12, pady=(6, 2))
        tk.Label(meta_header, text="🔍  SEO 메타 디스크립션",
                 font=("Malgun Gothic", 9, "bold"), bg=BG2, fg=ACCENT).pack(side="left")
        self._btn(meta_header, "복사", ACCENT2, self._copy_meta, pad=4).pack(side="right")

        self.meta_box = tk.Text(
            frame, font=("Malgun Gothic", 9),
            bg="#18182a", fg=FG, insertbackground=ACCENT,
            relief="flat", bd=0, wrap="word", height=3,
        )
        self.meta_box.pack(fill="x", padx=12, pady=(0, 4))

        # ── 해시태그 박스 ─────────────────────────────────
        tk.Frame(frame, bg=BORDER, height=1).pack(fill="x", padx=8, pady=(2, 0))

        tag_header = tk.Frame(frame, bg=BG2)
        tag_header.pack(fill="x", padx=12, pady=(6, 2))
        tk.Label(tag_header, text="🏷️  해시태그 (10개)",
                 font=("Malgun Gothic", 9, "bold"), bg=BG2, fg=ACCENT).pack(side="left")
        self._btn(tag_header, "복사", ACCENT2, self._copy_tags, pad=4).pack(side="right")

        self.tags_box = tk.Text(
            frame, font=("Malgun Gothic", 9),
            bg="#18182a", fg=SUCCESS, insertbackground=ACCENT,
            relief="flat", bd=0, wrap="word", height=2,
        )
        self.tags_box.pack(fill="x", padx=12, pady=(0, 8))

    # ── 탭: 주제 자동 생성 ───────────────────────────────
    def _build_tab_topics(self):
        frame = self._scroll_tab("  주제 풀  ")

        tk.Label(frame, text="카테고리별 주제 자동 생성 및 관리",
                 font=("Malgun Gothic", 11, "bold"), bg=BG2, fg=FG,
                 pady=10).pack(anchor="w", padx=16)
        tk.Frame(frame, bg=BORDER, height=1).pack(fill="x", padx=8, pady=(0, 8))

        # 카테고리 선택 + 주제 수
        opt_row = tk.Frame(frame, bg=BG2)
        opt_row.pack(fill="x", padx=16, pady=(0, 8))

        tk.Label(opt_row, text="카테고리:",
                 font=("Malgun Gothic", 10), bg=BG2, fg=FG).pack(side="left")
        self.topic_cat_var = tk.StringVar(value="전체")
        cat_options = ["전체"] + list(CATEGORIES.values())
        ttk.Combobox(
            opt_row, textvariable=self.topic_cat_var,
            values=cat_options, state="readonly",
            font=("Malgun Gothic", 10), width=14,
        ).pack(side="left", padx=8)

        tk.Label(opt_row, text="플랫폼:",
                 font=("Malgun Gothic", 10), bg=BG2, fg=FG).pack(side="left", padx=(12, 0))
        self.topic_platform_var = tk.StringVar(value="전체")
        ttk.Combobox(
            opt_row, textvariable=self.topic_platform_var,
            values=["전체"] + PLATFORMS, state="readonly",
            font=("Malgun Gothic", 10), width=10,
        ).pack(side="left", padx=8)

        tk.Label(opt_row, text="난이도:",
                 font=("Malgun Gothic", 10), bg=BG2, fg=FG).pack(side="left", padx=(12, 0))
        # "글 생성" 패널의 난이도 선택(self.level_var)을 그대로 따라간다.
        # 별도로 어긋나 있으면 거기서 "초보"를 골라도 주제 풀은 계속 "전체" 난이도로 생성되는
        # 혼란이 생기기 때문 (2026-08-26 실측 확인).
        self.topic_level_var = tk.StringVar(value=self.level_var.get())
        self.level_var.trace_add("write", lambda *_: self.topic_level_var.set(self.level_var.get()))
        ttk.Combobox(
            opt_row, textvariable=self.topic_level_var,
            values=["전체"] + LEVEL_NAMES, state="readonly",
            font=("Malgun Gothic", 10), width=8,
        ).pack(side="left", padx=8)

        tk.Label(opt_row, text="개수:",
                 font=("Malgun Gothic", 10), bg=BG2, fg=FG).pack(side="left", padx=(12, 0))
        self.topic_count_var = tk.IntVar(value=10)
        tk.Spinbox(
            opt_row, from_=5, to=20, textvariable=self.topic_count_var,
            font=("Malgun Gothic", 10), width=4,
            bg="#2e2e45", fg=FG, buttonbackground=BG2,
            relief="flat",
        ).pack(side="left", padx=6)

        # 버튼
        btn_row = tk.Frame(frame, bg=BG2)
        btn_row.pack(pady=6)
        self._btn(btn_row, "🌐 트렌드 확인",    FG2,     self._check_trends).pack(side="left", padx=4)
        self._btn(btn_row, "✨ 주제 생성",      ACCENT,  self._run_topic_gen).pack(side="left", padx=4)
        self._btn(btn_row, "📋 풀 현황",        ACCENT2, self._show_pool_status).pack(side="left", padx=4)

        tk.Frame(frame, bg=BORDER, height=1).pack(fill="x", padx=8, pady=(6, 0))

        # 주제 목록 (리스트박스 + 스크롤)
        list_frame = tk.Frame(frame, bg=BG2)
        list_frame.pack(fill="both", expand=True, padx=12, pady=8)

        self.topic_listbox = tk.Listbox(
            list_frame,
            font=("Malgun Gothic", 10),
            bg="#18182a", fg=FG,
            selectbackground=ACCENT, selectforeground="white",
            relief="flat", bd=0,
            activestyle="none",
            height=14,
        )
        scrollbar = ttk.Scrollbar(list_frame, orient="vertical",
                                  command=self.topic_listbox.yview)
        self.topic_listbox.config(yscrollcommand=scrollbar.set)
        self.topic_listbox.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.topic_listbox.bind("<Double-Button-1>", self._on_topic_select)

        # 리스트 하단 버튼
        list_btn_row = tk.Frame(frame, bg=BG2)
        list_btn_row.pack(pady=(0, 8))
        tk.Label(list_btn_row, text="더블클릭: 주제 선택 후 글 생성창에 입력",
                 font=("Malgun Gothic", 8), bg=BG2, fg=FG2).pack(side="left", padx=12)
        self._btn(list_btn_row, "🗑 선택 삭제", DANGER, self._delete_topic, pad=6).pack(side="right", padx=12)

        self.topic_gen_log = self._make_log(frame)
        self.topic_gen_log.config(height=5)

    # ── 탭: 중복 체크 ────────────────────────────────────
    def _build_tab_dupcheck(self):
        frame = tk.Frame(self.notebook, bg=BG2)
        self.notebook.add(frame, text="  중복 체크  ")

        tk.Label(frame, text="주제 중복 검사 결과",
                 font=("Malgun Gothic", 11, "bold"), bg=BG2, fg=FG,
                 pady=10).pack(anchor="w", padx=16)
        tk.Frame(frame, bg=BORDER, height=1).pack(fill="x", padx=8, pady=(0, 8))

        # DB 통계
        stat_row = tk.Frame(frame, bg=BG2)
        stat_row.pack(fill="x", padx=16, pady=(0, 8))
        self.db_stat_var = tk.StringVar(value="DB 로딩 중...")
        tk.Label(stat_row, textvariable=self.db_stat_var,
                 font=("Malgun Gothic", 9), bg=BG2, fg=FG2).pack(side="left")
        self._btn(stat_row, "DB 새로고침", ACCENT2, self._refresh_db_stat, pad=4).pack(side="right")

        tk.Frame(frame, bg=BORDER, height=1).pack(fill="x", padx=8, pady=(0, 8))

        self.dup_log = self._make_log(frame)
        self.after(500, self._refresh_db_stat)

    # ── 탭: 블로그 관리 ──────────────────────────────────
    def _build_tab_blogs(self):
        frame = self._scroll_tab("  블로그 관리  ")

        tk.Label(frame, text="블로그 URL 등록 및 크롤링",
                 font=("Malgun Gothic", 11, "bold"), bg=BG2, fg=FG,
                 pady=10).pack(anchor="w", padx=16)
        tk.Frame(frame, bg=BORDER, height=1).pack(fill="x", padx=8, pady=(0, 10))

        # URL 입력 행 (4개 블로그)
        db = load_db()
        self.blog_url_vars = {}
        for name in DEFAULT_BLOGS:
            saved_url = db["blogs"].get(name, {}).get("url", "")
            row = tk.Frame(frame, bg=BG2)
            row.pack(fill="x", padx=16, pady=4)
            tk.Label(row, text=f"{name}",
                     font=("Malgun Gothic", 10), bg=BG2, fg=FG,
                     width=18, anchor="w").pack(side="left")
            var = tk.StringVar(value=saved_url)
            self.blog_url_vars[name] = var
            tk.Entry(row, textvariable=var,
                     font=("Malgun Gothic", 9),
                     bg="#2e2e45", fg=FG, insertbackground=ACCENT,
                     relief="flat", bd=0).pack(side="left", fill="x", expand=True, ipady=5, padx=6)

        # 버튼 행
        btn_row = tk.Frame(frame, bg=BG2)
        btn_row.pack(pady=12)
        self._btn(btn_row, "💾  URL 저장",    ACCENT2, self._save_urls).pack(side="left", padx=6)
        self._btn(btn_row, "🌐  전체 크롤링", ACCENT,  self._crawl_all).pack(side="left", padx=6)

        tk.Frame(frame, bg=BORDER, height=1).pack(fill="x", padx=8, pady=(4, 8))

        # 노션 토큰 설정
        notion_section = tk.Frame(frame, bg=BG2)
        notion_section.pack(fill="x", padx=16, pady=(0, 8))
        tk.Label(notion_section, text="📋  노션 연동 설정",
                 font=("Malgun Gothic", 10, "bold"), bg=BG2, fg="#4a9eff").pack(anchor="w", pady=(0, 4))
        token_row = tk.Frame(notion_section, bg=BG2)
        token_row.pack(fill="x")
        tk.Label(token_row, text="Integration 토큰:", font=("Malgun Gothic", 9),
                 bg=BG2, fg=FG, width=17, anchor="w").pack(side="left")
        self._btn(token_row, "테스트", SUCCESS, self._test_notion_token, pad=6).pack(side="right", padx=(4, 0))
        _tok = load_token()
        tk.Label(token_row,
                 text=("설정됨 (환경변수 또는 .env)  " + _tok[:7] + "...")
                      if _tok else "미설정 — 환경변수 NOTION_TOKEN 을 설정하세요",
                 font=("Malgun Gothic", 9), bg=BG2,
                 fg=(SUCCESS if _tok else DANGER),
                 anchor="w").pack(side="left", fill="x", expand=True, padx=6)

        tk.Frame(frame, bg=BORDER, height=1).pack(fill="x", padx=8, pady=(8, 8))

        # 수동 추가
        manual_row = tk.Frame(frame, bg=BG2)
        manual_row.pack(fill="x", padx=16, pady=(0, 8))
        tk.Label(manual_row, text="수동 추가:",
                 font=("Malgun Gothic", 10), bg=BG2, fg=FG).pack(side="left")
        self._btn(manual_row, "+ 추가", SUCCESS, self._add_manual, pad=4).pack(side="right")
        self.manual_var = tk.StringVar()
        tk.Entry(manual_row, textvariable=self.manual_var,
                 font=("Malgun Gothic", 9),
                 bg="#2e2e45", fg=FG, insertbackground=ACCENT,
                 relief="flat", bd=0).pack(side="left", fill="x", expand=True, ipady=5, padx=6)

        self.blog_log = self._make_log(frame)

    # ── 탭: 인기글 분석 ──────────────────────────────────
    def _build_tab_stats(self):
        frame = self._scroll_tab("  📊 인기글  ")

        tk.Label(frame, text="블로그 인기글 조회수 분석 & 시리즈 주제 생성",
                 font=("Malgun Gothic", 11, "bold"), bg=BG2, fg=FG,
                 pady=10).pack(anchor="w", padx=16)
        tk.Frame(frame, bg=BORDER, height=1).pack(fill="x", padx=8, pady=(0, 8))

        # ── 설정 영역 (티스토리 블로그명 / 블로그스팟 URL + API 키) ──
        cfg = tk.Frame(frame, bg=BG2)
        cfg.pack(fill="x", padx=16, pady=(0, 6))

        settings = get_settings()

        # 티스토리 블로그 이름
        row1 = tk.Frame(cfg, bg=BG2)
        row1.pack(fill="x", pady=2)
        tk.Label(row1, text="티스토리 블로그명:", font=("Malgun Gothic", 9),
                 bg=BG2, fg=FG, width=18, anchor="w").pack(side="left")
        self.ts_blog_var = tk.StringVar(value=settings.get("tistory_blog", ""))
        tk.Entry(row1, textvariable=self.ts_blog_var, font=("Malgun Gothic", 9),
                 bg="#2e2e45", fg=FG, insertbackground=ACCENT,
                 relief="flat", bd=0).pack(side="left", fill="x", expand=True, ipady=4, padx=6)
        tk.Label(row1, text="예: myblog  (myblog.tistory.com)",
                 font=("Malgun Gothic", 8), bg=BG2, fg=FG2).pack(side="left", padx=4)

        # 블로그스팟 URL
        row2 = tk.Frame(cfg, bg=BG2)
        row2.pack(fill="x", pady=2)
        tk.Label(row2, text="블로그스팟 URL:", font=("Malgun Gothic", 9),
                 bg=BG2, fg=FG, width=18, anchor="w").pack(side="left")
        self.bs_url_var = tk.StringVar(value=settings.get("blogspot_url", ""))
        tk.Entry(row2, textvariable=self.bs_url_var, font=("Malgun Gothic", 9),
                 bg="#2e2e45", fg=FG, insertbackground=ACCENT,
                 relief="flat", bd=0).pack(side="left", fill="x", expand=True, ipady=4, padx=6)

        # 블로그스팟 API 키
        row3 = tk.Frame(cfg, bg=BG2)
        row3.pack(fill="x", pady=2)
        tk.Label(row3, text="Google API 키:", font=("Malgun Gothic", 9),
                 bg=BG2, fg=FG, width=18, anchor="w").pack(side="left")
        self._btn(row3, "저장", ACCENT2, self._save_stats_settings, pad=6).pack(side="right")
        self.bs_key_var = tk.StringVar(value=settings.get("blogspot_api_key", ""))
        tk.Entry(row3, textvariable=self.bs_key_var, font=("Malgun Gothic", 9),
                 bg="#2e2e45", fg=FG, insertbackground=ACCENT,
                 relief="flat", bd=0, show="*").pack(side="left", fill="x", expand=True, ipady=4, padx=6)

        tk.Frame(frame, bg=BORDER, height=1).pack(fill="x", padx=8, pady=(6, 6))

        # ── 버튼 행 ──────────────────────────────────────
        btn_row = tk.Frame(frame, bg=BG2)
        btn_row.pack(pady=(0, 6))
        self._btn(btn_row, "📝 네이버 수동", "#03c75a", self._open_naver_input).pack(side="left", padx=4)
        self._btn(btn_row, "📝 티스토리 수동", "#ff6600", self._open_tistory_input).pack(side="left", padx=4)
        self._btn(btn_row, "🔄 티스토리 자동", "#cc4400", self._fetch_tistory).pack(side="left", padx=4)
        self._btn(btn_row, "📝 블로그스팟 수동", "#4285f4", self._open_blogspot_input).pack(side="left", padx=4)
        self._btn(btn_row, "🔄 블로그스팟 자동", "#1a56b0", self._fetch_blogspot).pack(side="left", padx=4)
        self._btn(btn_row, "🏆 통합 순위", ACCENT, self._show_combined).pack(side="left", padx=4)

        tk.Frame(frame, bg=BORDER, height=1).pack(fill="x", padx=8, pady=(0, 4))

        # ── 결과 로그 ─────────────────────────────────────
        self.stats_log = self._make_log(frame)

        # ── 시리즈 생성 버튼 ─────────────────────────────
        series_row = tk.Frame(frame, bg=BG2)
        series_row.pack(fill="x", padx=16, pady=(4, 8))
        tk.Label(series_row, text="선택한 인기글 주제로:",
                 font=("Malgun Gothic", 9), bg=BG2, fg=FG2).pack(side="left")
        self._btn(series_row, "✨ 시리즈 주제 자동 생성", ACCENT,
                  self._generate_series_topics).pack(side="left", padx=8)
        tk.Label(series_row, text="← 통합 순위 확인 후 클릭",
                 font=("Malgun Gothic", 8), bg=BG2, fg=FG2).pack(side="left")

    # ══════════════════════════════════════════════════════
    # 글 생성
    # ══════════════════════════════════════════════════════

    def _on_generate(self):
        if self.is_running:
            return
        cat_num = self.selected_category.get()
        topic   = self.topic_var.get().strip()
        if cat_num == 0:
            messagebox.showwarning("알림", "카테고리를 선택해주세요.")
            return
        if not topic:
            messagebox.showwarning("알림", "세부 주제를 입력해주세요.")
            self.topic_entry.focus()
            return

        # 중복 사전 체크
        dupes = check_duplicate(topic)
        if dupes:
            top_match = dupes[0]
            msg = (
                f"비슷한 글이 이미 있어요! ({top_match['similarity']}% 유사)\n\n"
                f"기존 글: {top_match['title']}\n\n"
                f"그래도 생성할까요?"
            )
            if not messagebox.askyesno("중복 경고", msg):
                return

        self.is_running = True
        self.gen_btn.config(state="disabled", text="⏳ 생성 중...", bg=ACCENT2)
        self._clear_log()
        self.notebook.select(0)
        self.progress.start(12)

        platform = self.platform_var.get()
        language = self.language_var.get()
        level = self.level_var.get()
        threading.Thread(
            target=self._generate_worker, args=(cat_num, topic, platform, language, level), daemon=True
        ).start()

    def _generate_worker(self, cat_num: int, topic: str, platform: str, language: str = "한국어", level: str = "중급"):
        category = CATEGORIES[cat_num]
        try:
            self._log(self.log_box, f"🚀  [{category}]  {topic}  →  {platform} · {language} · {level}\n", "accent")

            self._log(self.log_box, "📋  목차 생성 중...", "dim")
            self._set_status("목차 생성 중...")
            outline = generate_outline(category, topic, platform, language, level)
            if not outline:
                err = get_last_cli_error()
                self._log(self.log_box, f"  ❌ 실패\n", "err")
                if err:
                    self._log(self.log_box, f"  {err}\n", "err")
                return
            self._log(self.log_box, "  완료\n", "ok")

            self._log(self.log_box, "🔍  목차 검토 중...", "dim")
            self._set_status("목차 검토 중...")
            if not review_outline(category, topic, outline, platform, language, level):
                self._log(self.log_box, "  ⚠ 재생성\n", "warn")
                outline = generate_outline(category, topic, platform, language, level)
            self._log(self.log_box, "  ✅ 목차 확정\n", "ok")

            content = ""
            final_score = 0
            report = None
            for attempt in range(1, MAX_RETRY + 1):
                self._log(self.log_box, f"✍️   글 생성 중... ({attempt}/{MAX_RETRY})", "dim")
                self._set_status(f"글 생성 중... ({attempt}번째)")
                new_content = generate_content(category, topic, outline, platform, language, level)
                if not new_content:
                    err = get_last_cli_error()
                    self._log(self.log_box, "  ⚠ 재시도\n", "warn")
                    if err:
                        self._log(self.log_box, f"  {err}\n", "err")
                    # 이전에 만든 글이 있으면 보존 (빈 응답으로 덮어쓰지 않음)
                    if content:
                        self._log(self.log_box, "  ℹ 이전 생성 글 유지\n", "dim")
                        break
                    continue
                content = new_content

                length, minimum, unit = measure_length(content, language)
                if minimum is None:
                    self._log(self.log_box, f"  {length:,}{unit} (기준 없음 — 한글 분량 기준에 맞춰 작성)\n", "ok")
                else:
                    self._log(self.log_box, f"  {length:,}{unit}\n",
                              "ok" if length >= minimum else "warn")
                    if length < minimum:
                        self._log(self.log_box, "  ⚠ 분량 부족\n", "warn"); continue

                self._log(self.log_box, "🧪  품질 검사 중... (규칙 + LLM)", "dim")
                self._set_status("품질 검사 중...")
                report = build_review_report(category, topic, content, platform, language, level)
                final_score = report["llm_score"]
                rule = report["rule_check"]
                self._log(self.log_box,
                          f"  규칙 {rule['score']}/100 · LLM {final_score}/50점\n",
                          "ok" if report["pass"] else "warn")
                for issue in rule["issues"]:
                    self._log(self.log_box, f"    - {issue}\n", "warn")
                if report["pass"]:
                    self._log(self.log_box, "✅  품질 통과!\n", "ok"); break
                if final_score == 0 and not rule["issues"]:
                    # 품질 검사 자체가 실패(빈 응답) → 글은 살리고 종료
                    err = get_last_cli_error()
                    self._log(self.log_box, "  ⚠ 품질 검사 응답 없음 — 글 내용으로 저장\n", "warn")
                    if err:
                        self._log(self.log_box, f"  {err}\n", "err")
                    break
                self._log(self.log_box, "⚠️  재생성\n", "warn")

            # 재검수 루프: 약점 타깃 수정 후 재채점 (더 높은 쪽 채택)
            if content and report and not report["pass"]:
                self._log(self.log_box, "🔧  재검수 수정 중...", "dim")
                self._set_status("재검수 수정 중...")
                content, report = revise_and_recheck(
                    category, topic, content, outline, report, platform, language, level)
                final_score = report["llm_score"]
                self._log(self.log_box,
                          f"  재검수 후: LLM {final_score}/50점"
                          f" ({'통과' if report['pass'] else '미달'})\n",
                          "ok" if report["pass"] else "warn")

            if content:
                self._set_status("메타 생성 중...")
                self._log(self.log_box, "🏷️   메타 & 해시태그 생성 중...", "dim")
                meta_info = generate_meta_info(category, topic, content, platform, language)
                self._log(self.log_box, "  완료\n", "ok")

                self._set_status("저장 중...")

                def _prog(msg):
                    tag = "ok" if "✅" in msg else ("warn" if "⚠" in msg else "dim")
                    self._log(self.log_box, msg + "\n", tag)

                file_path = save_files(category, topic, content, outline, platform,
                                       meta_info=meta_info, progress_callback=_prog,
                                       review_report=report, language=language)
                chars = count_chars_without_qa(content)
                passed = bool(report and report["pass"])
                save_log(category, topic, chars, final_score,
                         passed, str(file_path), platform, language)
                # 생성 글을 중복 DB에 등록 (미게시 초안도 이후 중복 검사에 포함)
                add_generated_title(topic)
                # 노션 연동을 위해 마지막 생성 글 정보 저장
                self.last_post = {"title": topic, "category": category, "path": str(file_path), "platform": platform}
                self.after(0, lambda: self.notion_status_var.set(f"[{platform}] 생성 완료 — 노션 연동 버튼을 눌러주세요"))
                self._show_result(content)
                self._show_meta(meta_info)
                self._set_status(f"✅ 완료! [{category}] [{platform}] [{language}] {topic}")
            else:
                self._log(self.log_box, "\n❌  생성 실패\n", "err")
                self._set_status("❌ 생성 실패")

        except Exception as e:
            self._log(self.log_box, f"\n❌  오류: {e}\n", "err")
            self._set_status("오류 발생")
        finally:
            self.after(0, self._on_done)

    # ══════════════════════════════════════════════════════
    # 주제 자동 생성
    # ══════════════════════════════════════════════════════

    def _on_auto_topic(self):
        """카테고리 선택 후 풀에서 자동으로 주제 꺼내기"""
        cat_num = self.selected_category.get()
        if cat_num == 0:
            messagebox.showwarning("알림", "먼저 카테고리를 선택해주세요.")
            return
        category = CATEGORIES[cat_num]
        platform = self.platform_var.get()
        level = self.level_var.get()
        topic = get_next_topic(category, platform, level)
        if topic:
            self.topic_var.set(topic)
            self.status_var.set(f"자동 주제 선택: {topic}")
        else:
            if messagebox.askyesno("주제 없음",
                                   f"[{category}] 주제 풀이 비어있어요.\n지금 바로 주제를 생성할까요?"):
                self.topic_cat_var.set(category)
                self.notebook.select(2)
                self._run_topic_gen()

    def _check_trends(self):
        self._clear_logbox(self.topic_gen_log)
        self._log(self.topic_gen_log, "🌐  Google Trends 수집 중...\n", "dim")
        def worker():
            trends = fetch_google_trends()
            if trends:
                self._log(self.topic_gen_log, f"  인기 키워드 {len(trends)}개:\n", "ok")
                for i, t in enumerate(trends[:15], 1):
                    self._log(self.topic_gen_log, f"  {i:2d}. {t}\n", "dim")
            else:
                self._log(self.topic_gen_log, "  수집 실패\n", "err")
        threading.Thread(target=worker, daemon=True).start()

    def _run_topic_gen(self):
        if self.is_running:
            return
        cat_sel = self.topic_cat_var.get()
        count   = self.topic_count_var.get()
        cats    = list(CATEGORIES.values()) if cat_sel == "전체" else [cat_sel]

        self.is_running = True
        self.progress.start(12)
        self._clear_logbox(self.topic_gen_log)

        def worker():
            platform_sel = self.topic_platform_var.get()
            platforms = PLATFORMS if platform_sel == "전체" else [platform_sel]
            level_sel = self.topic_level_var.get()
            levels = LEVEL_NAMES if level_sel == "전체" else [level_sel]
            def cb(msg, tag=""):
                self._log(self.topic_gen_log, msg, tag)
            refresh_topic_pool(cats, platforms=platforms, levels=levels,
                               topics_per_category=count, progress_callback=cb)
            self.after(0, self._refresh_topic_list)
            self.after(0, lambda: (
                self.progress.stop(),
                setattr(self, "is_running", False),
                self.status_var.set("주제 풀 갱신 완료"),
            ))
        threading.Thread(target=worker, daemon=True).start()

    def _show_pool_status(self):
        self._clear_logbox(self.topic_gen_log)
        status = get_pool_status()
        self._log(self.topic_gen_log, "📋  카테고리 × 플랫폼 × 난이도별 주제 풀 현황:\n\n", "accent")
        total = 0
        for cat, platform_counts in status.items():
            cat_total = sum(sum(lv.values()) for lv in platform_counts.values())
            cat_tag = "ok" if cat_total >= 5 else ("warn" if cat_total > 0 else "err")
            self._log(self.topic_gen_log, f"  [{cat}]  총 {cat_total}개\n", cat_tag)
            for p, level_counts in platform_counts.items():
                p_total = sum(level_counts.values())
                if p_total == 0:
                    continue
                tag = "ok" if p_total >= 3 else "warn"
                self._log(self.topic_gen_log, f"      {p}\n", tag)
                for lv, cnt in level_counts.items():
                    lv_tag = "ok" if cnt >= 3 else ("warn" if cnt > 0 else "err")
                    bar = "█" * min(cnt, 15)
                    self._log(self.topic_gen_log, f"        {lv:<6} {cnt:3d}개  {bar}\n", lv_tag)
            total += cat_total
        self._log(self.topic_gen_log, f"\n  총 {total}개 주제 대기 중\n", "dim")

    def _refresh_topic_list(self):
        """주제 리스트박스 갱신 (플랫폼·난이도별 분리 구조 반영)"""
        self.topic_listbox.delete(0, "end")
        cat_sel = self.topic_cat_var.get()
        platform_sel = self.topic_platform_var.get()
        level_sel = self.topic_level_var.get()
        pool = load_pool()

        cats_to_show = list(pool.keys()) if cat_sel == "전체" else [cat_sel]
        platforms_to_show = PLATFORMS if platform_sel == "전체" else [platform_sel]
        levels_to_show = LEVEL_NAMES if level_sel == "전체" else [level_sel]

        for cat in cats_to_show:
            cat_data = pool.get(cat, {})
            for platform in platforms_to_show:
                level_data = cat_data.get(platform, {})
                for level in levels_to_show:
                    topics = level_data.get(level, [])
                    for t in topics:
                        # 카테고리/플랫폼/난이도가 하나로 특정된 경우엔 레이블 생략
                        parts = []
                        if cat_sel == "전체":
                            parts.append(cat)
                        if platform_sel == "전체":
                            parts.append(platform)
                        if level_sel == "전체":
                            parts.append(level)
                        label = "".join(f"[{p}]" for p in parts) + ("  " if parts else "") + t
                        self.topic_listbox.insert("end", label)

    def _on_topic_select(self, event):
        """리스트박스 더블클릭 → 주제 입력창에 넣기"""
        sel = self.topic_listbox.curselection()
        if not sel:
            return
        item = self.topic_listbox.get(sel[0])
        # "[카테고리][플랫폼][난이도]  주제" 형태면 주제만 추출
        topic = re.sub(r"^(\[.+?\]\s*)+", "", item).strip()
        self.topic_var.set(topic)
        self.notebook.select(0)  # 진행 탭으로 이동
        self.status_var.set(f"주제 선택: {topic}")

    def _delete_topic(self):
        sel = self.topic_listbox.curselection()
        if not sel:
            return
        item = self.topic_listbox.get(sel[0])

        # 레이블에서 카테고리, 플랫폼, 난이도, 주제 파싱
        # 형태: 선택되지 않은("전체") 항목만 순서대로 "[값]"으로 붙음
        cat_sel      = self.topic_cat_var.get()
        platform_sel = self.topic_platform_var.get()
        level_sel    = self.topic_level_var.get()

        brackets = re.findall(r"\[(.+?)\]", item)
        topic    = re.sub(r"^(\[.+?\]\s*)+", "", item).strip()

        # _refresh_topic_list와 동일한 순서(cat, platform, level)로 "전체"인 값만 브래킷에서 소비
        it = iter(brackets)
        cat      = next(it, None) if cat_sel == "전체" else cat_sel
        platform = next(it, None) if platform_sel == "전체" else platform_sel
        level    = next(it, None) if level_sel == "전체" else level_sel
        platform = platform or "네이버"
        level    = level or "중급"

        if cat and platform and level:
            remove_topic(cat, platform, level, topic)
            self._refresh_topic_list()

    # ══════════════════════════════════════════════════════
    # 중복 체크
    # ══════════════════════════════════════════════════════

    def _on_check_dup(self):
        topic = self.topic_var.get().strip()
        if not topic:
            messagebox.showwarning("알림", "주제를 먼저 입력해주세요.")
            self.topic_entry.focus()
            return

        self.notebook.select(3)  # 중복 체크 탭으로 이동
        self._clear_logbox(self.dup_log)
        self._log(self.dup_log, f'검사 주제: "{topic}"\n\n', "accent")

        dupes = check_duplicate(topic)
        all_count = len(get_all_titles())

        self._log(self.dup_log, f"DB 저장 글 수: {all_count}개\n", "dim")
        self._log(self.dup_log, f"유사도 기준: {int(SIMILARITY_THRESHOLD*100)}% 이상\n\n", "dim")

        if not dupes:
            self._log(self.dup_log, "✅  중복 없음! 새로운 주제예요.\n", "ok")
        else:
            self._log(self.dup_log, f"⚠️  유사 글 {len(dupes)}개 발견:\n\n", "warn")
            for d in dupes:
                bar = "█" * (d["similarity"] // 10) + "░" * (10 - d["similarity"] // 10)
                self._log(self.dup_log,
                          f"  [{bar}] {d['similarity']}%  {d['title']}\n",
                          "warn" if d["similarity"] < 80 else "err")

    def _refresh_db_stat(self):
        db = load_db()
        total = sum(len(v.get("titles", [])) for v in db["blogs"].values())
        blog_count = len([k for k in db["blogs"] if k != "manual"])
        last = db.get("last_updated", "없음")[:16].replace("T", " ")
        self.db_stat_var.set(
            f"등록된 블로그: {blog_count}개  |  저장된 글 제목: {total}개  |  마지막 업데이트: {last}"
        )

    # ══════════════════════════════════════════════════════
    # 블로그 관리
    # ══════════════════════════════════════════════════════

    def _save_urls(self):
        db = load_db()
        for name, var in self.blog_url_vars.items():
            url = var.get().strip()
            if name not in db["blogs"]:
                db["blogs"][name] = {"url": "", "titles": [], "last_crawled": ""}
            db["blogs"][name]["url"] = url
        save_db(db)
        self._log(self.blog_log, "✅  URL 저장 완료\n", "ok")

    def _crawl_all(self):
        if self.is_running:
            return
        self._save_urls()
        self.is_running = True
        self.progress.start(12)
        threading.Thread(target=self._crawl_worker, daemon=True).start()

    def _crawl_worker(self):
        self._clear_logbox(self.blog_log)
        self._log(self.blog_log, "🌐  크롤링 시작...\n\n", "accent")
        self._set_status("블로그 크롤링 중...")

        db = load_db()
        total_added = 0
        for name, var in self.blog_url_vars.items():
            url = var.get().strip()
            if not url:
                self._log(self.blog_log, f"  - {name}: URL 없음\n", "dim")
                continue
            self._log(self.blog_log, f"  {name} 크롤링 중...", "dim")
            try:
                added, new_titles = update_blog_db(name, url)
                total_added += added
                self._log(self.blog_log, f"  +{added}개 추가\n", "ok")
                for t in new_titles[:5]:
                    self._log(self.blog_log, f"      • {t}\n", "dim")
                if len(new_titles) > 5:
                    self._log(self.blog_log,
                              f"      ... 외 {len(new_titles)-5}개\n", "dim")
            except Exception as e:
                self._log(self.blog_log, f"  ❌ 실패: {e}\n", "err")

        self._log(self.blog_log,
                  f"\n완료: 총 {total_added}개 새 글 추가\n", "ok")
        self._set_status(f"크롤링 완료: {total_added}개 추가")
        self.after(0, lambda: (
            self.progress.stop(),
            setattr(self, "is_running", False),
            self._refresh_db_stat(),
        ))

    def _add_manual(self):
        title = self.manual_var.get().strip()
        if not title:
            return
        add_title_manually(title)
        self._log(self.blog_log, f"✅  수동 추가: {title}\n", "ok")
        self.manual_var.set("")
        self._refresh_db_stat()

    def _test_notion_token(self):
        token = load_token()
        if not token:
            messagebox.showwarning("알림", "토큰을 먼저 입력해주세요.")
            return
        self._log(self.blog_log, "🔍  노션 토큰 확인 중...", "dim")
        def worker():
            ok = validate_token(token)
            if ok:
                self._log(self.blog_log, "  ✅ 연결 성공!\n", "ok")
            else:
                self._log(self.blog_log, "  ❌ 연결 실패 (토큰 확인 필요)\n", "err")
        threading.Thread(target=worker, daemon=True).start()

    def _sync_to_notion(self):
        if not self.last_post["title"]:
            messagebox.showwarning("알림", "먼저 글을 생성해주세요.")
            return
        token = load_token()
        if not token:
            messagebox.showwarning(
                "노션 토큰 없음",
                "블로그 관리 탭 > 노션 연동 설정에서 Integration 토큰을 입력해주세요."
            )
            return

        self.notion_btn.config(state="disabled", text="⏳ 연동 중...", bg=ACCENT2)
        self.notion_status_var.set("노션에 업로드 중...")

        def worker():
            try:
                result = sync_post_to_notion(
                    title=self.last_post["title"],
                    category=self.last_post["category"],
                    output_path=self.last_post["path"],
                )
                self.after(0, lambda: self.notion_status_var.set(
                    f"✅ 노션 연동 완료! ({result['date']})"
                ))
            except Exception as e:
                self.after(0, lambda: self.notion_status_var.set(f"❌ 실패: {str(e)[:60]}"))
                self.after(0, lambda: messagebox.showerror("노션 연동 실패", str(e)))
            finally:
                self.after(0, lambda: self.notion_btn.config(
                    state="normal", text="📋  노션 연동", bg="#4a9eff"
                ))
        threading.Thread(target=worker, daemon=True).start()

    # ══════════════════════════════════════════════════════
    # 인기글 분석
    # ══════════════════════════════════════════════════════

    def _save_stats_settings(self):
        save_settings(
            tistory_blog=self.ts_blog_var.get().strip(),
            blogspot_url=self.bs_url_var.get().strip(),
            blogspot_api_key=self.bs_key_var.get().strip(),
        )
        self.status_var.set("설정 저장 완료")

    def _open_naver_input(self):
        """네이버 인기글 수동 입력 다이얼로그"""
        win = tk.Toplevel(self)
        win.title("네이버 인기글 수동 입력")
        win.geometry("560x420")
        win.configure(bg=BG2)
        win.resizable(False, False)

        tk.Label(win, text="네이버 블로그 인기글 입력",
                 font=("Malgun Gothic", 12, "bold"), bg=BG2, fg=FG).pack(pady=(14, 4))
        tk.Label(win,
                 text="형식: 제목 | 조회수  (한 줄에 하나)\n예)  Teams 사용법 정리 | 12,450",
                 font=("Malgun Gothic", 9), bg=BG2, fg=FG2).pack()

        text_area = tk.Text(win, font=("Malgun Gothic", 10),
                            bg="#18182a", fg=FG, insertbackground=ACCENT,
                            relief="flat", bd=0, wrap="word", height=14)
        text_area.pack(fill="both", expand=True, padx=16, pady=8)

        # 기존 저장 데이터 불러오기
        existing = load_stats().get("naver", [])
        if existing:
            for p in existing:
                text_area.insert("end", f"{p['title']} | {p['views']:,}\n")

        def _save():
            raw = text_area.get("1.0", "end").strip()
            if not raw:
                return
            posts = parse_naver_text(raw)
            saved = save_naver_manual(posts)
            self._clear_logbox(self.stats_log)
            self._log(self.stats_log, f"✅  네이버 인기글 {len(saved)}개 저장 완료\n\n", "ok")
            for i, p in enumerate(saved, 1):
                self._log(self.stats_log, f"  {i:2d}. {p['title'][:40]}  — {p['views']:,}회\n", "dim")
            self.status_var.set("네이버 인기글 저장 완료")
            win.destroy()

        self._btn(win, "💾 저장", ACCENT, _save).pack(pady=(0, 14))

    def _open_tistory_input(self):
        """티스토리 인기글 수동 입력 다이얼로그"""
        win = tk.Toplevel(self)
        win.title("티스토리 인기글 수동 입력")
        win.geometry("560x420")
        win.configure(bg=BG2)
        win.resizable(False, False)

        tk.Label(win, text="티스토리 블로그 인기글 입력",
                 font=("Malgun Gothic", 12, "bold"), bg=BG2, fg=FG).pack(pady=(14, 4))
        tk.Label(win,
                 text="형식: 제목 | 조회수  (한 줄에 하나)\n예)  파이썬 독학 방법 완벽 정리 | 8,320",
                 font=("Malgun Gothic", 9), bg=BG2, fg=FG2).pack()

        text_area = tk.Text(win, font=("Malgun Gothic", 10),
                            bg="#18182a", fg=FG, insertbackground=ACCENT,
                            relief="flat", bd=0, wrap="word", height=14)
        text_area.pack(fill="both", expand=True, padx=16, pady=8)

        existing = load_stats().get("tistory", [])
        if existing:
            for p in existing:
                text_area.insert("end", f"{p['title']} | {p['views']:,}\n")

        def _save():
            raw = text_area.get("1.0", "end").strip()
            if not raw:
                return
            from blog_stats import parse_naver_text  # 동일 파싱 형식
            posts = parse_naver_text(raw)
            saved = save_tistory_manual(posts)
            self._clear_logbox(self.stats_log)
            self._log(self.stats_log, f"✅  티스토리 인기글 {len(saved)}개 저장 완료\n\n", "ok")
            for i, p in enumerate(saved, 1):
                self._log(self.stats_log, f"  {i:2d}. {p['title'][:40]}  — {p['views']:,}회\n", "dim")
            self.status_var.set("티스토리 인기글 저장 완료")
            win.destroy()

        self._btn(win, "💾 저장", "#ff6600", _save).pack(pady=(0, 14))

    def _open_blogspot_input(self):
        """블로그스팟 인기글 수동 입력 다이얼로그"""
        win = tk.Toplevel(self)
        win.title("블로그스팟 인기글 수동 입력")
        win.geometry("560x420")
        win.configure(bg=BG2)
        win.resizable(False, False)

        tk.Label(win, text="블로그스팟 블로그 인기글 입력",
                 font=("Malgun Gothic", 12, "bold"), bg=BG2, fg=FG).pack(pady=(14, 4))
        tk.Label(win,
                 text="형식: 제목 | 조회수  (한 줄에 하나)\n예)  How to Use Google Sheets | 5,120",
                 font=("Malgun Gothic", 9), bg=BG2, fg=FG2).pack()

        text_area = tk.Text(win, font=("Malgun Gothic", 10),
                            bg="#18182a", fg=FG, insertbackground=ACCENT,
                            relief="flat", bd=0, wrap="word", height=14)
        text_area.pack(fill="both", expand=True, padx=16, pady=8)

        existing = load_stats().get("blogspot", [])
        if existing:
            for p in existing:
                text_area.insert("end", f"{p['title']} | {p['views']:,}\n")

        def _save():
            raw = text_area.get("1.0", "end").strip()
            if not raw:
                return
            from blog_stats import parse_naver_text
            posts = parse_naver_text(raw)
            saved = save_blogspot_manual(posts)
            self._clear_logbox(self.stats_log)
            self._log(self.stats_log, f"✅  블로그스팟 인기글 {len(saved)}개 저장 완료\n\n", "ok")
            for i, p in enumerate(saved, 1):
                self._log(self.stats_log, f"  {i:2d}. {p['title'][:40]}  — {p['views']:,}회\n", "dim")
            self.status_var.set("블로그스팟 인기글 저장 완료")
            win.destroy()

        self._btn(win, "💾 저장", "#4285f4", _save).pack(pady=(0, 14))

    def _fetch_tistory(self):
        blog = self.ts_blog_var.get().strip()
        if not blog:
            messagebox.showwarning("알림", "티스토리 블로그명을 입력해주세요.")
            return
        if self.is_running:
            return
        self.is_running = True
        self.progress.start(12)
        self._clear_logbox(self.stats_log)
        self._log(self.stats_log, f"🔄  티스토리 [{blog}] 인기글 조회 중...\n\n", "accent")

        def worker():
            def cb(msg):
                self._log(self.stats_log, msg, "dim")
            posts = fetch_tistory_top(blog, top_n=10, progress_callback=cb)
            self.after(0, lambda: self._show_platform_result("티스토리", posts))
            self.after(0, lambda: (
                self.progress.stop(),
                setattr(self, "is_running", False),
                self.status_var.set("티스토리 인기글 조회 완료"),
            ))
        threading.Thread(target=worker, daemon=True).start()

    def _fetch_blogspot(self):
        url = self.bs_url_var.get().strip()
        key = self.bs_key_var.get().strip()
        if not url:
            messagebox.showwarning("알림", "블로그스팟 URL을 입력해주세요.")
            return
        if not key:
            messagebox.showwarning("알림", "Google API 키를 입력해주세요.\n(console.cloud.google.com에서 발급)")
            return
        if self.is_running:
            return
        self.is_running = True
        self.progress.start(12)
        self._clear_logbox(self.stats_log)
        self._log(self.stats_log, f"🔄  블로그스팟 [{url}] 인기글 조회 중...\n\n", "accent")

        def worker():
            def cb(msg):
                self._log(self.stats_log, msg, "dim")
            posts = fetch_blogspot_top(url, key, top_n=10, progress_callback=cb)
            self.after(0, lambda: self._show_platform_result("블로그스팟", posts))
            self.after(0, lambda: (
                self.progress.stop(),
                setattr(self, "is_running", False),
                self.status_var.set("블로그스팟 인기글 조회 완료"),
            ))
        threading.Thread(target=worker, daemon=True).start()

    def _show_platform_result(self, platform: str, posts: list):
        if not posts:
            self._log(self.stats_log, f"  ❌ {platform} 데이터 없음\n", "err")
            return
        self._log(self.stats_log, f"\n🏆  {platform} 인기글 TOP {len(posts)}\n", "accent")
        for i, p in enumerate(posts, 1):
            bar = "█" * min(int(p["views"] / max(posts[0]["views"], 1) * 15), 15)
            self._log(self.stats_log,
                      f"  {i:2d}. [{p['views']:>7,}회]  {bar}  {p['title'][:45]}\n", "ok")

    def _show_combined(self):
        """전 플랫폼 통합 순위"""
        combined = get_combined_top(top_n=10)
        self._clear_logbox(self.stats_log)
        if not combined:
            self._log(self.stats_log, "데이터가 없어요.\n각 플랫폼 조회 후 다시 눌러주세요.\n", "warn")
            return
        self._log(self.stats_log, "🏆  전 플랫폼 통합 인기글 TOP 10\n\n", "accent")
        for i, p in enumerate(combined, 1):
            platform_color = {"네이버": "ok", "티스토리": "warn", "블로그스팟": "accent"}.get(p["platform"], "dim")
            self._log(self.stats_log,
                      f"  {i:2d}. [{p['views']:>7,}회] ", "dim")
            self._log(self.stats_log, f"[{p['platform']}]", platform_color)
            self._log(self.stats_log, f"  {p['title'][:50]}\n", "dim")

    def _generate_series_topics(self):
        """통합 순위 상위 글 기반 시리즈 주제 생성 → 주제 풀에 추가"""
        combined = get_combined_top(top_n=5)
        if not combined:
            messagebox.showwarning("알림", "먼저 인기글을 조회해주세요.")
            return

        cat_num = self.selected_category.get()
        if cat_num == 0:
            messagebox.showwarning("알림", "카테고리를 선택해주세요.")
            return

        category = CATEGORIES[cat_num]
        platform = self.platform_var.get()
        level = self.level_var.get()

        top_titles = "\n".join([f"- {p['title']} ({p['views']:,}회)" for p in combined])
        self._clear_logbox(self.stats_log)
        self._log(self.stats_log, f"✨  [{category}] 시리즈 주제 생성 중...\n\n", "accent")
        self._log(self.stats_log, f"기준 인기글:\n{top_titles}\n\n", "dim")

        if self.is_running:
            return
        self.is_running = True
        self.progress.start(12)

        def worker():
            from topic_generator import _call_ai, add_topics_to_pool
            from tone_guide import PLATFORM_RULES
            platform_rule = PLATFORM_TOPIC_RULES_STR(platform)

            prompt = f"""아래 인기글들을 분석해서, 같은 주제를 더 깊이 파고드는 시리즈 후속 글 주제를 10개 생성해주세요.

카테고리: {category}
타겟 플랫폼: {platform}

조회수 높은 인기글 목록:
{top_titles}

조건:
1. 인기글과 같은 카테고리·주제를 다루되, 더 세부적이거나 심화된 내용
2. 이미 다룬 내용과 겹치지 않는 새로운 각도
3. {platform} 플랫폼에 맞는 제목 형식 사용
4. 연도(2026)를 포함하면 좋음

출력 (번호와 주제만):
1. 주제1
2. 주제2
...
10. 주제10"""

            response = _call_ai(prompt)
            import re as _re
            topics = []
            for line in response.splitlines():
                m = _re.match(r"^\d+[.)]\s+(.+)$", line.strip())
                if m:
                    topics.append(m.group(1).strip())

            if topics:
                added = add_topics_to_pool(category, platform, level, topics)
                self.after(0, lambda: self._log(
                    self.stats_log,
                    f"✅  시리즈 주제 {added}개 → [{platform}] 주제 풀에 추가 완료!\n",
                    "ok"
                ))
                self.after(0, lambda: self._log(
                    self.stats_log,
                    "  주제 풀 탭에서 확인하세요.\n", "dim"
                ))
                for i, t in enumerate(topics, 1):
                    self.after(0, lambda t=t, i=i: self._log(
                        self.stats_log, f"  {i:2d}. {t}\n", "dim"
                    ))
            else:
                self.after(0, lambda: self._log(self.stats_log, "  ❌ 주제 생성 실패\n", "err"))

            self.after(0, lambda: (
                self.progress.stop(),
                setattr(self, "is_running", False),
                self.status_var.set("시리즈 주제 생성 완료"),
            ))
        threading.Thread(target=worker, daemon=True).start()

    # ══════════════════════════════════════════════════════
    # 공통 헬퍼
    # ══════════════════════════════════════════════════════

    def _bind_wheel_recursive(self, widget, handler):
        """widget과 그 하위 위젯 전부에 마우스 휠을 바인딩.
        자식 위젯이 캔버스 표면을 다 덮으면 캔버스 자체의 <Enter>는 거의 발생하지 않으므로,
        스크롤 영역 안의 모든 위젯에 직접 걸어야 어디에 마우스를 둬도 휠이 먹는다."""
        widget.bind("<MouseWheel>", handler)
        for child in widget.winfo_children():
            self._bind_wheel_recursive(child, handler)

    def _scroll_tab(self, title: str) -> tk.Frame:
        """스크롤 가능한 노트북 탭을 만들고, 내용을 채울 내부 프레임을 반환."""
        outer = tk.Frame(self.notebook, bg=BG2)
        self.notebook.add(outer, text=title)
        canvas = tk.Canvas(outer, bg=BG2, highlightthickness=0)
        scrollbar = ttk.Scrollbar(outer, orient="vertical", command=canvas.yview)
        inner = tk.Frame(canvas, bg=BG2)
        inner.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
        canvas.create_window((0, 0), window=inner, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        def _wheel(event):
            canvas.yview_scroll(-1 if event.delta > 0 else 1, "units")

        canvas.bind("<MouseWheel>", _wheel)
        # inner는 호출부가 이 함수 리턴 뒤에 채우므로, 다 채워진 다음(after_idle)에 재귀 바인딩한다.
        self.after_idle(lambda: self._bind_wheel_recursive(inner, _wheel))
        return inner

    def _make_log(self, parent) -> scrolledtext.ScrolledText:
        box = scrolledtext.ScrolledText(
            parent, font=("Consolas", 9),
            bg="#18182a", fg=FG, insertbackground=ACCENT,
            relief="flat", bd=0, state="disabled", wrap="word",
        )
        box.pack(fill="both", expand=True, padx=0, pady=0)
        box.tag_config("ok",     foreground=SUCCESS)
        box.tag_config("warn",   foreground=WARNING)
        box.tag_config("err",    foreground=DANGER)
        box.tag_config("accent", foreground=ACCENT)
        box.tag_config("dim",    foreground=FG2)
        return box

    def _log(self, box, msg: str, tag: str = ""):
        def _do():
            box.config(state="normal")
            box.insert("end", msg, tag)
            box.see("end")
            box.config(state="disabled")
        self.after(0, _do)

    def _clear_log(self):
        self.log_box.config(state="normal")
        self.log_box.delete("1.0", "end")
        self.log_box.config(state="disabled")
        self.result_box.delete("1.0", "end")

    def _clear_logbox(self, box):
        box.config(state="normal")
        box.delete("1.0", "end")
        box.config(state="disabled")

    def _set_status(self, msg: str):
        self.after(0, lambda: self.status_var.set(msg))

    def _show_result(self, content: str):
        def _do():
            self.result_box.delete("1.0", "end")
            self.result_box.insert("end", content)
            self.notebook.select(1)
        self.after(0, _do)

    def _show_meta(self, meta_info: dict):
        def _do():
            self.meta_box.delete("1.0", "end")
            self.meta_box.insert("end", meta_info.get("meta", ""))
            self.tags_box.delete("1.0", "end")
            self.tags_box.insert("end", meta_info.get("tags", ""))
        self.after(0, _do)

    def _copy_meta(self):
        text = self.meta_box.get("1.0", "end").strip()
        if text:
            self.clipboard_clear()
            self.clipboard_append(text)
            self.status_var.set("메타 디스크립션 복사 완료!")

    def _copy_tags(self):
        text = self.tags_box.get("1.0", "end").strip()
        if text:
            self.clipboard_clear()
            self.clipboard_append(text)
            self.status_var.set("해시태그 복사 완료!")

    def _open_output_folder(self):
        """생성된 파일의 폴더를 탐색기로 열기"""
        path = self.last_post.get("path", "")
        if path:
            folder = str(Path(path).parent)
        else:
            folder = str(OUTPUT_DIR)

        folder_path = Path(folder)
        if not folder_path.exists():
            folder_path = OUTPUT_DIR
            folder_path.mkdir(exist_ok=True)

        try:
            if sys.platform == "win32":
                os.startfile(str(folder_path.resolve()))
            else:
                subprocess.Popen(["xdg-open", str(folder_path.resolve())])
            self.status_var.set(f"폴더 열기: {folder_path.resolve()}")
        except Exception as e:
            self.status_var.set(f"폴더 열기 실패: {e}")

    def _on_done(self):
        self.is_running = False
        self.progress.stop()
        self.gen_btn.config(state="normal", text="▶  글 생성", bg=ACCENT)

    def _btn(self, parent, text, color, cmd, pad=8):
        return tk.Button(
            parent, text=text,
            font=("Malgun Gothic", 10, "bold"),
            bg=color, fg="white",
            activebackground=ACCENT2, activeforeground="white",
            relief="flat", bd=0,
            padx=pad, pady=7,
            cursor="hand2",
            command=cmd,
        )


if __name__ == "__main__":
    import multiprocessing
    multiprocessing.freeze_support()
    root = tk.Tk()
    app = BlogApp(root)
    app.pack(fill="both", expand=True)
    root.mainloop()
