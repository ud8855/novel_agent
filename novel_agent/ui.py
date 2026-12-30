import io
import json
import traceback
import contextlib
import threading
import tkinter as tk
from tkinter import messagebox, scrolledtext
from pathlib import Path

from .orchestrator import NovelAgent
from .llm import ProviderManager


class NovelUI:
    def __init__(self, root=None):
        self.win = root or tk.Tk()
        self.win.title("Novel Agent - 小说创作工作台")
        self.win.geometry("1280x820")
        self.win.minsize(960, 640)

        self.sidebar_visible = True
        self.current_agent = None
        self.provider_manager = ProviderManager()

        self._build_topbar()
        self._build_body()
        self._build_sidebar()
        self._show_welcome()

    def _build_topbar(self):
        self.topbar = tk.Frame(self.win, bg="#2b2b2b", height=44)
        self.topbar.pack(side="top", fill="x")
        self.topbar.pack_propagate(False)

        self.hamburger = tk.Button(
            self.topbar, text="☰", font=("Arial", 18),
            bg="#2b2b2b", fg="white", bd=0,
            activebackground="#3c3c3c", activeforeground="white",
            cursor="hand2", command=self.toggle_sidebar, padx=10,
        )
        self.hamburger.pack(side="left", padx=(6, 4))

        tk.Label(self.topbar, text="Novel Agent", bg="#2b2b2b",
                 fg="white", font=("Arial", 13, "bold")).pack(side="left", padx=6)

        self.project_label = tk.Label(self.topbar, text="📖 未打开项目",
                                      bg="#2b2b2b", fg="#bbbbbb",
                                      font=("Arial", 10))
        self.project_label.pack(side="right", padx=14)

        self.provider_label = tk.Label(self.topbar, text="", bg="#2b2b2b",
                                       fg="#7fd67f", font=("Arial", 10))
        self.provider_label.pack(side="right", padx=6)
        self._refresh_provider_label()

    def _refresh_provider_label(self):
        active = self.provider_manager.get_active()
        if active:
            self.provider_label.config(
                text=f"🤖 {active.name} / {active.model}", fg="#7fd67f")
        else:
            self.provider_label.config(
                text="🤖 mock 模式（未配置 API Key）", fg="#f0a04b")

    def _build_body(self):
        self.body = tk.Frame(self.win)
        self.body.pack(side="top", fill="both", expand=True)

        self.sidebar = tk.Frame(self.body, bg="#f4f4f4", width=230)
        self.sidebar.pack(side="left", fill="y")
        self.sidebar.pack_propagate(False)

        self.content = tk.Frame(self.body, bg="white")
        self.content.pack(side="left", fill="both", expand=True)

    def _build_sidebar(self):
        btn_kw = dict(bg="#f4f4f4", fg="#333", bd=0, anchor="w",
                      padx=14, pady=8, font=("Arial", 10), cursor="hand2",
                      activebackground="#e0e0e0")

        tk.Button(self.sidebar, text="✨ 一键新建", command=self.quick_new,
                  bg="#4CAF50", fg="white", bd=0, anchor="w",
                  padx=14, pady=12, font=("Arial", 12, "bold"),
                  cursor="hand2", activebackground="#45a049"
                  ).pack(fill="x", padx=8, pady=(10, 4))

        tk.Button(self.sidebar, text="📖 打开项目", command=self.open_project,
                  **btn_kw).pack(fill="x")

        self._divider()
        self._section("写作")
        tk.Button(self.sidebar, text="✍️ 写章节", command=self.write_panel,
                  **btn_kw).pack(fill="x")
        tk.Button(self.sidebar, text="📋 查看状态", command=self.status_panel,
                  **btn_kw).pack(fill="x")
        tk.Button(self.sidebar, text="🔍 全书体检", command=self.audit_panel,
                  **btn_kw).pack(fill="x")
        tk.Button(self.sidebar, text="📈 张力曲线", command=self.pace_panel,
                  **btn_kw).pack(fill="x")

        self._divider()
        self._section("档案")
        tk.Button(self.sidebar, text="🕐 时间线",
                  command=lambda: self.view_panel("timeline"),
                  **btn_kw).pack(fill="x")
        tk.Button(self.sidebar, text="🧠 知识边界",
                  command=lambda: self.view_panel("knowledge"),
                  **btn_kw).pack(fill="x")
        tk.Button(self.sidebar, text="📖 术语表",
                  command=lambda: self.view_panel("glossary"),
                  **btn_kw).pack(fill="x")
        tk.Button(self.sidebar, text="💰 数字账本",
                  command=lambda: self.view_panel("numbers"),
                  **btn_kw).pack(fill="x")
        tk.Button(self.sidebar, text="🗺️ 地图",
                  command=lambda: self.view_panel("map"),
                  **btn_kw).pack(fill="x")
        tk.Button(self.sidebar, text="🎬 场景",
                  command=lambda: self.view_panel("scene"),
                  **btn_kw).pack(fill="x")
        tk.Button(self.sidebar, text="🔖 道具",
                  command=lambda: self.view_panel("prop"),
                  **btn_kw).pack(fill="x")
        tk.Button(self.sidebar, text="👤 人物档案",
                  command=self.character_panel, **btn_kw).pack(fill="x")

        self._divider()
        self._section("系统")
        tk.Button(self.sidebar, text="📚 版本历史",
                  command=lambda: self.view_panel("history"),
                  **btn_kw).pack(fill="x")
        tk.Button(self.sidebar, text="⚙️ AI 设置",
                  command=self.ai_settings_panel, **btn_kw).pack(fill="x")
        tk.Button(self.sidebar, text="💾 导出",
                  command=self.export_panel, **btn_kw).pack(fill="x")

    def _divider(self):
        tk.Frame(self.sidebar, bg="#dddddd", height=1).pack(fill="x", pady=6)

    def _section(self, title):
        tk.Label(self.sidebar, text=title, bg="#f4f4f4", fg="#999",
                 font=("Arial", 9, "bold"), anchor="w"
                 ).pack(fill="x", padx=14, pady=(4, 2))

    def toggle_sidebar(self):
        if self.sidebar_visible:
            self.sidebar.pack_forget()
            self.sidebar_visible = False
        else:
            self.sidebar.pack(side="left", fill="y", before=self.content)
            self.sidebar_visible = True

    def _clear_content(self):
        for w in self.content.winfo_children():
            w.destroy()

    def _show_text(self, text: str):
        w = scrolledtext.ScrolledText(self.content, font=("Consolas", 10),
                                      wrap="word")
        w.pack(fill="both", expand=True, padx=12, pady=12)
        w.insert("1.0", text)
        w.config(state="disabled")

    def _capture(self, fn) -> str:
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                fn()
        except Exception as e:
            buf.write(f"❌ {e}\n{traceback.format_exc()}")
        return buf.getvalue()

    def _require_agent(self) -> bool:
        if self.current_agent is None:
            messagebox.showwarning("提示", "请先新建或打开一个项目")
            return False
        return True

    def _show_welcome(self):
        self._clear_content()
        f = tk.Frame(self.content, bg="white")
        f.pack(expand=True)
        tk.Label(f, text="Novel Agent", bg="white", fg="#333",
                 font=("Arial", 30, "bold")).pack(pady=(0, 6))
        tk.Label(f, text="AI 辅助小说创作工作台", bg="white", fg="#888",
                 font=("Arial", 14)).pack(pady=(0, 34))
        tk.Button(f, text="✨ 一键新建项目", command=self.quick_new,
                  bg="#4CAF50", fg="white", font=("Arial", 15, "bold"),
                  bd=0, padx=36, pady=16, cursor="hand2",
                  activebackground="#45a049").pack(pady=8)
        tk.Button(f, text="📖 打开已有项目", command=self.open_project,
                  bg="#2196F3", fg="white", font=("Arial", 14),
                  bd=0, padx=36, pady=14, cursor="hand2",
                  activebackground="#1976d2").pack(pady=8)
        tk.Label(f, text="左上角 ☰ 可折叠/展开侧边栏", bg="white",
                 fg="#aaa", font=("Arial", 10)).pack(pady=(30, 0))

    def quick_new(self):
        dlg = tk.Toplevel(self.win)
        dlg.title("一键新建")
        dlg.geometry("520x460")
        dlg.transient(self.win)
        dlg.grab_set()

        tk.Label(dlg, text="书名：", font=("Arial", 11)).pack(
            anchor="w", padx=20, pady=(16, 4))
        title_var = tk.StringVar(value="新小说")
        tk.Entry(dlg, textvariable=title_var, font=("Arial", 12)).pack(
            fill="x", padx=20)

        tk.Label(dlg, text="一句话简介：", font=("Arial", 11)).pack(
            anchor="w", padx=20, pady=(12, 4))
        brief_text = tk.Text(dlg, height=5, font=("Arial", 11))
        brief_text.pack(fill="x", padx=20)
        brief_text.insert("1.0", "一个关于……的故事")

        row = tk.Frame(dlg)
        row.pack(fill="x", padx=20, pady=(12, 0))
        tk.Label(row, text="章节数：", font=("Arial", 11)).pack(side="left")
        chapters_var = tk.IntVar(value=30)
        tk.Entry(row, textvariable=chapters_var, width=6,
                 font=("Arial", 11)).pack(side="left", padx=(0, 16))
        tk.Label(row, text="卷数：", font=("Arial", 11)).pack(side="left")
        volumes_var = tk.IntVar(value=3)
        tk.Entry(row, textvariable=volumes_var, width=6,
                 font=("Arial", 11)).pack(side="left")

        tk.Label(dlg,
                 text="创建会自动生成：世界观 / 势力 / 人物 / 关系 /\n"
                      "大纲 / 风格 / 地图 / 场景 / 道具 / 辅助档案",
                 fg="#888", font=("Arial", 9), justify="left"
                 ).pack(anchor="w", padx=20, pady=(14, 0))

        def do_create():
            title = title_var.get().strip()
            brief = brief_text.get("1.0", "end").strip()
            if not title or not brief:
                messagebox.showwarning("提示", "书名和简介不能为空")
                return
            dlg.destroy()
            self._create_project(title, brief,
                                 chapters_var.get(), volumes_var.get())

        tk.Button(dlg, text="🚀 一键创建", command=do_create,
                  bg="#4CAF50", fg="white", font=("Arial", 13, "bold"),
                  bd=0, padx=28, pady=10, cursor="hand2",
                  activebackground="#45a049").pack(pady=18)

    def _create_project(self, title, brief, chapters, volumes):
        self._clear_content()
        header = tk.Frame(self.content, bg="white")
        header.pack(fill="x", padx=16, pady=(14, 6))
        tk.Label(header, text=f"🚀 正在创建《{title}》…", bg="white",
                 fg="#333", font=("Arial", 15, "bold")).pack(side="left")

        log = scrolledtext.ScrolledText(self.content, font=("Consolas", 10),
                                        wrap="word")
        log.pack(fill="both", expand=True, padx=16, pady=10)
        log.insert("end", f"书名：{title}\n简介：{brief}\n"
                          f"章节：{chapters}  卷数：{volumes}\n\n")

        def safe_append(msg):
            try:
                if log.winfo_exists():
                    log.insert("end", msg)
                    log.see("end")
                    log.update_idletasks()
            except Exception:
                pass

        def task():
            try:
                agent = NovelAgent(title)
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    agent.bootstrap(brief, chapters, volumes)

                def done():
                    self.current_agent = agent
                    self.project_label.config(text=f"📖 {title}")
                    safe_append(buf.getvalue())
                    safe_append("\n✅ 创建完成！")
                self.win.after(0, done)
            except Exception as e:
                self.win.after(0, lambda m=str(e): safe_append(f"\n❌ {m}"))

        threading.Thread(target=task, daemon=True).start()

    def open_project(self):
        projects_dir = Path("projects")
        if not projects_dir.exists():
            messagebox.showinfo("提示", "还没有项目，请先一键新建")
            return
        projects = sorted(p.name for p in projects_dir.iterdir() if p.is_dir())
        if not projects:
            messagebox.showinfo("提示", "还没有项目")
            return
        dlg = tk.Toplevel(self.win)
        dlg.title("打开项目")
        dlg.geometry("360x420")
        dlg.transient(self.win)
        dlg.grab_set()
        tk.Label(dlg, text="选择一个项目：",
                 font=("Arial", 12)).pack(pady=12)
        lb = tk.Listbox(dlg, font=("Arial", 11))
        lb.pack(fill="both", expand=True, padx=12)
        for p in projects:
            lb.insert("end", p)

        def do_open():
            sel = lb.curselection()
            if not sel:
                return
            title = lb.get(sel[0])
            dlg.destroy()
            self.current_agent = NovelAgent(title)
            self.project_label.config(text=f"📖 {title}")
            self.status_panel()

        tk.Button(dlg, text="打开", command=do_open, bg="#2196F3",
                  fg="white", font=("Arial", 11, "bold"), bd=0,
                  padx=24, pady=8, cursor="hand2").pack(pady=12)

    def write_panel(self):
        if not self._require_agent():
            return
        self._clear_content()
        tk.Label(self.content, text="✍️ 写章节", bg="white",
                 font=("Arial", 18, "bold")
                 ).pack(anchor="w", padx=20, pady=(18, 6))
        bar = tk.Frame(self.content, bg="white")
        bar.pack(fill="x", padx=20, pady=6)

        tk.Label(bar, text="从：", bg="white").pack(side="left")
        start_var = tk.IntVar(value=1)
        tk.Entry(bar, textvariable=start_var, width=6).pack(side="left")
        tk.Label(bar, text="  到：", bg="white").pack(side="left")
        end_var = tk.IntVar(value=1)
        tk.Entry(bar, textvariable=end_var, width=6).pack(side="left")
        tk.Label(bar, text="  每章字数：", bg="white").pack(side="left")
        words_var = tk.IntVar(value=2500)
        tk.Entry(bar, textvariable=words_var, width=8).pack(side="left")
        overwrite_var = tk.BooleanVar(value=False)
        tk.Checkbutton(bar, text="覆盖已写章节", variable=overwrite_var,
                       bg="white").pack(side="left", padx=10)

        log = scrolledtext.ScrolledText(self.content, font=("Consolas", 10),
                                        wrap="word", height=20)
        log.pack(fill="both", expand=True, padx=20, pady=10)

        def safe_append(msg):
            try:
                if log.winfo_exists():
                    log.insert("end", msg)
                    log.see("end")
                    log.update_idletasks()
            except Exception:
                pass

        def run():
            agent = self.current_agent
            start, end = start_var.get(), end_var.get()
            words, overwrite = words_var.get(), overwrite_var.get()

            def task():
                try:
                    buf = io.StringIO()
                    with contextlib.redirect_stdout(buf):
                        agent.write_range(start, end, words, overwrite=overwrite)
                    self.win.after(0, lambda: safe_append(buf.getvalue()))
                    self.win.after(0, lambda: safe_append("\n✅ 完成！"))
                except Exception as e:
                    self.win.after(0, lambda m=str(e):
                                   safe_append(f"\n❌ {m}"))

            threading.Thread(target=task, daemon=True).start()

        tk.Button(bar, text="🚀 开始写", command=run, bg="#4CAF50",
                  fg="white", font=("Arial", 11, "bold"), bd=0,
                  padx=18, pady=6, cursor="hand2",
                  activebackground="#45a049").pack(side="right")

    def status_panel(self):
        if not self._require_agent():
            return
        self._clear_content()
        self._show_text(self._capture(lambda: self.current_agent.status()))

    def audit_panel(self):
        if not self._require_agent():
            return
        self._clear_content()
        tk.Label(self.content, text="🔍 全书体检", bg="white",
                 font=("Arial", 18, "bold")
                 ).pack(anchor="w", padx=20, pady=(18, 6))
        out = scrolledtext.ScrolledText(self.content, font=("Consolas", 10),
                                        wrap="word")
        out.pack(fill="both", expand=True, padx=20, pady=10)

        def run():
            out.delete("1.0", "end")
            out.insert("1.0", self._capture(lambda: self.current_agent.audit()))

        tk.Button(self.content, text="▶ 运行体检", command=run,
                  bg="#FF9800", fg="white", font=("Arial", 11, "bold"),
                  bd=0, padx=22, pady=8, cursor="hand2").pack(pady=8)

    def pace_panel(self):
        if not self._require_agent():
            return
        self._clear_content()
        self._show_text(self._capture(lambda: self.current_agent.pace()))

    def view_panel(self, kind: str):
        if not self._require_agent():
            return
        self._clear_content()
        mapping = {
            "timeline":  lambda: self.current_agent.timeline_view(),
            "knowledge": lambda: self.current_agent.knowledge_view(),
            "glossary":  lambda: self.current_agent.glossary_view(),
            "numbers":   lambda: self.current_agent.numbers_view(),
            "map":       lambda: self.current_agent.map_view(full=True),
            "scene":     lambda: self.current_agent.scene_view(),
            "prop":      lambda: self.current_agent.prop_view(),
            "history":   lambda: self.current_agent.history(),
        }
        if kind in mapping:
            self._show_text(self._capture(mapping[kind]))

    def character_panel(self):
        if not self._require_agent():
            return
        self._clear_content()
        tk.Label(self.content, text="👤 人物档案", bg="white",
                 font=("Arial", 18, "bold")
                 ).pack(anchor="w", padx=20, pady=(18, 6))
        chars = self.current_agent.characters()
        if not chars:
            tk.Label(self.content, text="还没有人物", bg="white",
                     fg="#888").pack(pady=20)
            return
        body = tk.Frame(self.content, bg="white")
        body.pack(fill="both", expand=True, padx=16, pady=10)
        left = tk.Frame(body, bg="white", width=220)
        left.pack(side="left", fill="y")
        left.pack_propagate(False)
        right = tk.Frame(body, bg="white")
        right.pack(side="left", fill="both", expand=True, padx=(10, 0))
        detail = scrolledtext.ScrolledText(right, font=("Consolas", 10),
                                           wrap="word")
        detail.pack(fill="both", expand=True)

        def show(cid):
            txt = self._capture(lambda: self.current_agent.character_view(cid))
            detail.delete("1.0", "end")
            detail.insert("1.0", txt)

        for c in chars:
            tk.Button(left, text=f"{c.id}\n{c.name}",
                      command=lambda cid=c.id: show(cid),
                      bg="#f4f4f4", fg="#333", bd=0, anchor="w",
                      padx=10, pady=6, font=("Arial", 10), cursor="hand2",
                      justify="left").pack(fill="x", pady=2)

    def ai_settings_panel(self):
        self._clear_content()
        tk.Label(self.content, text="⚙️ AI Provider 设置", bg="white",
                 font=("Arial", 18, "bold")
                 ).pack(anchor="w", padx=20, pady=(18, 4))
        tk.Label(self.content,
                 text=f"配置文件：{self.provider_manager.config_path}",
                 bg="white", fg="#888", font=("Arial", 10)
                 ).pack(anchor="w", padx=20)
        box = scrolledtext.ScrolledText(self.content, font=("Consolas", 10),
                                        wrap="word", height=20)
        box.pack(fill="both", expand=True, padx=20, pady=10)
        snapshot = {
            "active": self.provider_manager.active_name,
            "providers": [
                {"name": p.name, "type": p.type,
                 "base_url": p.base_url, "model": p.model,
                 "api_key_env": p.api_key_env, "available": p.available}
                for p in self.provider_manager.list_all()
            ],
        }
        box.insert("1.0", json.dumps(snapshot, ensure_ascii=False, indent=2))
        box.config(state="disabled")
        tk.Label(self.content,
                 text="提示：编辑 providers.json 或在环境变量设置对应 API Key 后，点下方按钮重新加载",
                 bg="white", fg="#888", font=("Arial", 9)).pack()

        def reload():
            self.provider_manager.load()
            self._refresh_provider_label()
            if self.current_agent:
                title = self.current_agent.title
                self.current_agent = NovelAgent(title)
            self.ai_settings_panel()

        tk.Button(self.content, text="🔄 重新加载", command=reload,
                  bg="#2196F3", fg="white", font=("Arial", 11), bd=0,
                  padx=20, pady=6, cursor="hand2").pack(pady=10)

    def export_panel(self):
        if not self._require_agent():
            return
        self._clear_content()
        tk.Label(self.content, text="💾 导出", bg="white",
                 font=("Arial", 18, "bold")
                 ).pack(anchor="w", padx=20, pady=(18, 10))
        frame = tk.Frame(self.content, bg="white")
        frame.pack(pady=10)

        def do_export(fmt):
            out = self._capture(
                lambda: self.current_agent.export(fmt=fmt))
            messagebox.showinfo("导出结果", out)

        for fmt, label in [("md", "Markdown"), ("txt", "TXT"),
                           ("epub", "EPUB"), ("docx", "DOCX"),
                           ("json", "JSON")]:
            tk.Button(frame, text=f"导出 {label}",
                      command=lambda f=fmt: do_export(f),
                      bg="#2196F3", fg="white", font=("Arial", 11),
                      bd=0, padx=24, pady=8, width=16,
                      cursor="hand2").pack(pady=4)

    def run(self):
        self.win.mainloop()


def launch_ui(root: str = "projects"):
    ui = NovelUI()
    ui.run()