"""Embeddable AleFrontier workspace, with a standalone desktop entry point."""
from __future__ import annotations

import os
import queue
import threading
import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox, scrolledtext, ttk

from studio_core import CleaningOptions, InputError, Studio, SUPPORTED_PLATFORMS, read_draft

WORKSPACE = Path(__file__).resolve().parent.parent
STATUS_NAMES = {"RUNNING": "실행 중 / 중단 여부 확인", "COMPLETED": "처리 완료", "REVIEW": "검토 필요", "FAILED": "실패"}
KIND_NAMES = {"DATA": "데이터 정제", "PIPELINE": "연속 작업", "BLOG": "블로그 원고"}


class StudioFrame(ttk.Frame):
    def __init__(self, master, service=None):
        super().__init__(master, padding=14)
        self.service = service or Studio(WORKSPACE / ".studio")
        self.results = queue.Queue()
        self.busy = False
        self.latest_output = None
        self.source = tk.StringVar(self)
        self.encoding = tk.StringVar(self, value="utf-8-sig")
        self.separator = tk.StringVar(self, value="쉼표")
        self.sheet = tk.StringVar(self)
        self.required = tk.StringVar(self)
        self.trim = tk.BooleanVar(self, value=True)
        self.drop_blank = tk.BooleanVar(self, value=True)
        self.deduplicate = tk.BooleanVar(self, value=False)
        self.platform = tk.StringVar(self, value="워드프레스")
        self.meta = tk.StringVar(self)
        self.tags = tk.StringVar(self)
        self.output_root = tk.StringVar(self, value=str(self.service.output_root()))
        self.status = tk.StringVar(self, value="준비됨 · 모든 결과는 로컬에 저장됩니다.")
        self.overview = tk.StringVar(self)
        self.actions = []
        ttk.Label(self, text="AleFrontier Studio", font=("맑은 고딕", 19, "bold")).pack(anchor="w")
        ttk.Label(self, text="데이터 정제부터 작업 자동화와 블로그 검토까지", padding=(0, 4, 0, 12)).pack(anchor="w")
        self.tabs = ttk.Notebook(self)
        self.tabs.pack(fill="both", expand=True)
        self.pages = {}
        for name in ("홈", "데이터", "자동화", "블로그", "작업 이력", "설정"):
            page = ttk.Frame(self.tabs, padding=14)
            self.pages[name] = page
            self.tabs.add(page, text=f"  {name}  ")
        self._home()
        self._data()
        self._automation()
        self._blog()
        self._history()
        self._settings()
        ttk.Label(self, textvariable=self.status, padding=(0, 10, 0, 0), wraplength=900).pack(anchor="w")
        self.refresh_history()
        self.poll_id = self.after(100, self._poll)

    def destroy(self):
        if self.poll_id:
            self.after_cancel(self.poll_id)
            self.poll_id = None
        super().destroy()

    def can_close(self):
        if self.busy:
            messagebox.showinfo("작업 실행 중", "작업이 끝난 뒤 종료하세요.", parent=self)
            return False
        if self.editor.edit_modified() and self.editor.get("1.0", "end").strip():
            return messagebox.askyesno("종료", "저장하지 않은 원고 변경이 있습니다. 종료할까요?", parent=self)
        return True

    def button(self, parent, text, command, *, action=False):
        button = ttk.Button(parent, text=text, command=command)
        button.pack(side="left", padx=(0, 8), pady=6)
        if action:
            self.actions.append(button)
        return button

    def field(self, parent, label, variable, values=None):
        row = ttk.Frame(parent)
        row.pack(fill="x", pady=4)
        ttk.Label(row, text=label, width=18).pack(side="left")
        if values:
            widget = ttk.Combobox(row, textvariable=variable, values=values, state="readonly", width=22)
        else:
            widget = ttk.Entry(row, textvariable=variable)
        widget.pack(side="left", fill="x", expand=True)
        return row

    def _home(self):
        page = self.pages["홈"]
        ttk.Label(page, text="오늘의 작업", font=("맑은 고딕", 15, "bold")).pack(anchor="w", pady=(0, 14))
        ttk.Label(page, textvariable=self.overview, font=("맑은 고딕", 11), wraplength=850).pack(anchor="w")
        ttk.Separator(page).pack(fill="x", pady=18)
        for title, description in (
            ("데이터", "CSV·TSV·Excel 파일을 선택하고 공백, 빈 행, 중복 처리 규칙을 정합니다."),
            ("자동화", "정제 → 품질 보고서 → 전달용 ZIP → 블로그 초안을 한 번에 생성합니다."),
            ("블로그", "원고를 편집하고 플랫폼 규칙으로 검사한 뒤 검토용 파일을 저장합니다."),
        ):
            row = ttk.Frame(page)
            row.pack(fill="x", pady=8)
            ttk.Button(row, text=title, width=14, command=lambda name=title: self.tabs.select(self.pages[name])).pack(side="left")
            ttk.Label(row, text=description, wraplength=620, padding=(14, 0)).pack(side="left")
        row = ttk.Frame(page)
        row.pack(fill="x", pady=14)
        self.button(row, "합성 샘플로 시작", self.load_sample)
        ttk.Label(page, text="WordPress: 미연결 · 현재 버전은 원고 준비와 검사까지 제공합니다.\n예약 실행과 고객 배포용 설치 프로그램은 후속 단계입니다.", wraplength=820).pack(anchor="w", pady=12)

    def _data(self):
        page = self.pages["데이터"]
        row = self.field(page, "입력 파일", self.source)
        ttk.Button(row, text="파일 선택", command=self.choose_source).pack(side="left", padx=(8, 0))
        self.field(page, "CSV 인코딩", self.encoding, ("utf-8-sig", "cp949"))
        self.field(page, "CSV/TSV 구분자", self.separator, ("쉼표", "탭", "세미콜론"))
        self.field(page, "Excel 시트 이름", self.sheet)
        self.field(page, "필수 열 (쉼표 구분)", self.required)
        row = ttk.Frame(page)
        row.pack(fill="x", pady=8)
        for label, variable in (("앞뒤 공백 정리", self.trim), ("빈 행 제거", self.drop_blank), ("동일 행 중복 제거", self.deduplicate)):
            ttk.Checkbutton(row, text=label, variable=variable).pack(side="left", padx=(0, 18))
        ttk.Label(page, text="최대 25 MB / 50,000행 / 200열. Excel 다중 시트는 시트 이름을 지정하세요.\n원본 보존 · 날짜/금액 문자열 유지 · 수식 셀은 값으로 저장한 사본 필요 · CSV 수식 시작 문자는 보호 처리", wraplength=880).pack(anchor="w")
        row = ttk.Frame(page)
        row.pack(fill="x")
        self.button(row, "정제 및 보고서 생성", self.run_data, action=True)
        self.button(row, "최근 결과 폴더", self.open_latest)
        self.data_result = scrolledtext.ScrolledText(page, height=8, wrap="word", font=("맑은 고딕", 10), state="disabled")
        self.data_result.pack(fill="both", expand=True, pady=(8, 0))

    def _automation(self):
        page = self.pages["자동화"]
        ttk.Label(page, text="데이터 작업을 콘텐츠 준비까지 연결", font=("맑은 고딕", 14, "bold")).pack(anchor="w", pady=(0, 14))
        ttk.Label(page, text="1. 데이터 탭에서 파일과 정제 규칙 선택\n2. 정제 CSV와 집계 보고서 생성\n3. CSV·보고서·안내문만 담은 delivery.zip 생성\n4. 집계 건수로 블로그 초안 생성 및 WordPress 규칙 검사", justify="left", wraplength=850).pack(anchor="w")
        ttk.Label(page, text="선택한 파일", padding=(0, 16, 0, 2)).pack(anchor="w")
        ttk.Label(page, textvariable=self.source, wraplength=850).pack(anchor="w")
        row = ttk.Frame(page)
        row.pack(fill="x", pady=12)
        self.button(row, "파일과 규칙 설정", lambda: self.tabs.select(self.pages["데이터"]))
        self.button(row, "연속 작업 실행", lambda: self.run_data(pipeline=True), action=True)
        ttk.Label(page, text="전달 ZIP에는 선택한 파일의 정제 데이터가 포함됩니다. 공유 전 내용을 검토하세요.\n블로그 초안은 원본 행과 열 이름을 포함하지 않으며 작성·검토가 필요합니다.\n작업은 버튼으로 실행하며, 앱을 닫은 동안 예약 실행되지 않습니다.", wraplength=850).pack(anchor="w", pady=14)

    def _blog(self):
        page = self.pages["블로그"]
        self.field(page, "플랫폼", self.platform, SUPPORTED_PLATFORMS)
        self.field(page, "메타 설명", self.meta)
        self.field(page, "태그 (공백 구분)", self.tags)
        row = ttk.Frame(page)
        row.pack(fill="x")
        self.button(row, "원고 불러오기", self.choose_draft, action=True)
        self.button(row, "검사 및 사본 저장", self.save_blog, action=True)
        self.button(row, "최근 결과 폴더", self.open_latest)
        self.editor = scrolledtext.ScrolledText(page, wrap="word", undo=True, height=10, font=("맑은 고딕", 10))
        self.editor.pack(fill="both", expand=True, pady=6)
        self.blog_result = scrolledtext.ScrolledText(page, wrap="word", height=5, font=("맑은 고딕", 9), state="disabled")
        self.blog_result.pack(fill="x")

    def _history(self):
        page = self.pages["작업 이력"]
        row = ttk.Frame(page)
        row.pack(fill="x")
        self.button(row, "새로고침", self.refresh_history)
        self.button(row, "선택한 결과 폴더", self.open_selected)
        self.button(row, "선택한 원고 이어쓰기", self.resume_selected, action=True)
        holder = ttk.Frame(page)
        holder.pack(fill="both", expand=True)
        self.history_tree = ttk.Treeview(holder, columns=("created", "kind", "status", "summary"), show="headings")
        for key, title, width in (("created", "시간 (로컬)", 150), ("kind", "작업", 100), ("status", "상태", 130), ("summary", "결과", 390)):
            self.history_tree.heading(key, text=title)
            self.history_tree.column(key, width=width, minwidth=70)
        scrollbar = ttk.Scrollbar(holder, orient="vertical", command=self.history_tree.yview)
        self.history_tree.configure(yscrollcommand=scrollbar.set)
        scrollbar.pack(side="right", fill="y")
        self.history_tree.pack(fill="both", expand=True)
        ttk.Label(page, text="최근 200건. 강제 종료 당시 실행 중이던 작업은 결과 파일을 확인하고 새로 실행하세요.", wraplength=850).pack(anchor="w", pady=8)

    def _settings(self):
        page = self.pages["설정"]
        row = self.field(page, "결과 저장 폴더", self.output_root)
        ttk.Button(row, text="폴더 선택", command=self.choose_output).pack(side="left", padx=8)
        row = ttk.Frame(page)
        row.pack(fill="x")
        self.button(row, "설정 저장", self.save_settings, action=True)
        ttk.Label(page, text="작업마다 새 폴더를 생성합니다. 저장 위치를 바꿔도 이전 결과는 이동하지 않습니다.\n설정과 작업 이력: " + str(self.service.root) + "\n\n연결 상태\nWordPress: 미연결\n외부 업로드: 제공하지 않음\n\n기존 AI 블로그 생성기는 관제실의 블로그 메뉴에서 사용할 수 있습니다.\n생성된 Markdown 원고는 이 화면에서 불러와 검토할 수 있습니다.", wraplength=850, justify="left").pack(anchor="w", pady=20)

    @staticmethod
    def show_text(widget, text):
        widget.configure(state="normal")
        widget.delete("1.0", "end")
        widget.insert("1.0", text)
        widget.configure(state="disabled")

    def choose_source(self):
        path = filedialog.askopenfilename(parent=self, filetypes=[("데이터 파일", "*.csv *.tsv *.xlsx")])
        if path:
            self.source.set(path)
            self.separator.set("탭" if Path(path).suffix.lower() == ".tsv" else "쉼표")
            self.sheet.set("")

    def load_sample(self):
        self.source.set(str(WORKSPACE / "products/01-data-cleaning-toolkit/synthetic_sample_orders.csv"))
        self.encoding.set("utf-8-sig")
        self.separator.set("쉼표")
        self.sheet.set("")
        self.required.set("")
        self.tabs.select(self.pages["데이터"])

    def _start(self, operation, callback):
        if self.busy:
            return
        self.busy = True
        self.editor.configure(state="disabled")
        for button in self.actions:
            button.configure(state="disabled")
        self.status.set("처리 중 · 완료 결과가 작업 이력에 저장됩니다.")

        def work():
            try:
                self.results.put((True, operation(), callback))
            except Exception as exc:
                self.results.put((False, str(exc) if isinstance(exc, InputError) else "파일을 읽을 수 없습니다. 형식과 접근 권한을 확인하세요.", None))
        threading.Thread(target=work, daemon=True).start()

    def _poll(self):
        try:
            success, result, callback = self.results.get_nowait()
        except queue.Empty:
            pass
        else:
            self.busy = False
            self.editor.configure(state="normal")
            for button in self.actions:
                button.configure(state="normal")
            if success:
                self.latest_output = Path(result["output"])
                self.status.set(f"{STATUS_NAMES[result['status']]} · {self.latest_output}")
                try:
                    callback(result)
                except Exception:
                    self.status.set("작업은 저장되었지만 화면을 갱신하지 못했습니다. 작업 이력에서 결과를 확인하세요.")
            else:
                self.status.set("처리 실패 · " + result)
                messagebox.showerror("처리 실패", result, parent=self)
            self.refresh_history()
        self.poll_id = self.after(100, self._poll)

    def run_data(self, pipeline=False):
        if not self.source.get().strip():
            messagebox.showinfo("입력 파일", "데이터 탭에서 파일을 선택하세요.", parent=self)
            return
        source = Path(self.source.get())
        options = CleaningOptions(trim=self.trim.get(), drop_blank=self.drop_blank.get(), deduplicate=self.deduplicate.get(),
                                  required=tuple(part.strip() for part in self.required.get().split(",") if part.strip()),
                                  encoding=self.encoding.get(), delimiter={"쉼표": ",", "탭": "\t", "세미콜론": ";"}[self.separator.get()], sheet=self.sheet.get().strip())
        if pipeline and self.editor.get("1.0", "end").strip():
            if not messagebox.askyesno("블로그 편집 내용", "연속 작업 완료 후 편집기의 내용을 새 초안으로 바꿉니다. 계속할까요?", parent=self):
                return

        def done(result):
            from studio_core import report_markdown
            self.show_text(self.data_result, report_markdown(result["report"]))
            if pipeline:
                self.load_draft(Path(result["output"]) / "draft.md")
                self.show_text(self.blog_result, "집계 기반 초안입니다. 설명과 참고 링크를 보완하고 검사 및 사본 저장을 실행하세요.")
        self._start(lambda: self.service.run_data(source, options, pipeline=pipeline), done)

    def load_draft(self, path):
        content, metadata = read_draft(path)
        self.editor.delete("1.0", "end")
        self.editor.insert("1.0", content)
        self.editor.edit_modified(False)
        self.platform.set(metadata.get("platform") if metadata.get("platform") in SUPPORTED_PLATFORMS else "워드프레스")
        self.meta.set(metadata.get("meta", ""))
        self.tags.set(metadata.get("tags", ""))
        self.show_text(self.blog_result, "원고를 불러왔습니다. 검사 및 사본 저장으로 현재 원고를 확인하세요.")
        self.tabs.select(self.pages["블로그"])

    def confirm_replace(self):
        return not self.editor.get("1.0", "end").strip() or messagebox.askyesno("원고 불러오기", "현재 편집 내용을 선택한 원고로 바꿀까요? 저장하지 않은 변경은 사라집니다.", parent=self)

    def choose_draft(self):
        path = filedialog.askopenfilename(parent=self, filetypes=[("원고", "*.md *.txt")])
        if path and self.confirm_replace():
            try:
                self.load_draft(Path(path))
            except Exception:
                messagebox.showerror("원고 불러오기", "UTF-8 원고와 메타데이터 형식을 확인하세요.", parent=self)

    def save_blog(self):
        content, platform, meta, tags = self.editor.get("1.0", "end-1c"), self.platform.get(), self.meta.get(), self.tags.get()

        def done(result):
            report = result["validation"]
            lines = [f"{report['verdict']} · {report['score']}점 · 발행되지 않음"]
            lines.extend(f"[{issue['severity']}] {issue['message']}" for issue in report["issues"])
            self.show_text(self.blog_result, "\n".join(lines))
            self.editor.edit_modified(False)
        self._start(lambda: self.service.save_blog(content, platform, meta, tags), done)

    def refresh_history(self):
        from datetime import datetime
        rows = self.service.history()
        self.history_rows = {row["id"]: row for row in rows}
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        for row in rows:
            created = datetime.fromisoformat(row["created"]).astimezone().strftime("%m-%d %H:%M:%S")
            self.history_tree.insert("", "end", iid=row["id"], values=(created, KIND_NAMES.get(row["kind"], row["kind"]), STATUS_NAMES[row["status"]], row["summary"]))
        self.overview.set(f"최근 작업 {len(rows)}건    |    처리 완료 {sum(r['status'] == 'COMPLETED' for r in rows)}    |    검토 필요 {sum(r['status'] == 'REVIEW' for r in rows)}    |    실패 {sum(r['status'] == 'FAILED' for r in rows)}")

    def open_folder(self, path):
        if not path or not Path(path).is_dir():
            messagebox.showinfo("결과 폴더", "아직 생성된 결과 폴더가 없습니다.", parent=self)
            return
        try:
            os.startfile(str(path))
        except OSError:
            messagebox.showerror("결과 폴더", "폴더를 열 수 없습니다. 작업 이력의 저장 위치를 확인하세요.", parent=self)

    def open_latest(self):
        self.open_folder(self.latest_output)

    def selected_output(self):
        selected = self.history_tree.selection()
        return Path(self.history_rows[selected[0]]["output"]) if selected else None

    def open_selected(self):
        self.open_folder(self.selected_output())

    def resume_selected(self):
        output = self.selected_output()
        if not output or not (output / "draft.md").is_file():
            messagebox.showinfo("원고 이어쓰기", "원고가 포함된 작업을 선택하세요.", parent=self)
            return
        if self.confirm_replace():
            try:
                self.load_draft(output / "draft.md")
            except Exception:
                messagebox.showerror("원고 이어쓰기", "저장된 원고를 읽지 못했습니다.", parent=self)

    def choose_output(self):
        path = filedialog.askdirectory(parent=self)
        if path:
            self.output_root.set(path)

    def save_settings(self):
        try:
            self.service.set_output_root(self.output_root.get())
            self.status.set("결과 저장 위치를 저장했습니다.")
        except Exception:
            messagebox.showerror("설정 저장", "저장 가능한 절대 폴더 경로를 지정하세요.", parent=self)


def main():
    root = tk.Tk()
    root.title("AleFrontier Studio · 통합 도구")
    root.geometry("1120x820")
    root.minsize(940, 700)
    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure("TFrame", background="#f4f6f8")
    style.configure("TLabel", background="#f4f6f8", foreground="#203047", font=("맑은 고딕", 10))
    style.configure("TButton", padding=(10, 7), font=("맑은 고딕", 10))
    app = StudioFrame(root)
    app.pack(fill="both", expand=True)

    def close():
        if app.can_close():
            root.destroy()
    root.protocol("WM_DELETE_WINDOW", close)
    root.mainloop()


if __name__ == "__main__":
    main()
