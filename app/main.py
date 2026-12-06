"""Dark, manually launched AI Workstation dashboard.

The UI includes an optional text-only OpenAI chat connection. Agent execution,
network, hardware, and SDR operations are not connected. Powerful permissions remain disabled.
"""
from __future__ import annotations

import threading
import tkinter as tk
from tkinter import messagebox, ttk

from app.command_ai import DEFAULT_MODEL, CommandAIError, ask_command_ai
from app.store import Store


BG = "#061426"
PANEL = "#0b2038"
PANEL_ALT = "#102b49"
BLUE = "#087fd1"
CYAN = "#36d9ff"
GREEN = "#24e66b"
TEXT = "#eaf5ff"
MUTED = "#9bb5ce"
YELLOW = "#ffd43b"
RED = "#ff637d"


class WorkstationApp:
    STATES = ("Stopped", "Running", "Paused")
    NAV = (
        "Work Station", "AI Agents", "Network Core", "Resource Sharing",
        "Hardware Control", "Security & Permissions", "Settings", "About",
    )

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.store = Store()
        # A previous crash or forced close must never resume a session automatically.
        self.state = "Stopped"
        self.store.set_state(self.state)
        self.root.title("AI Workstation — Founder Control Center")
        self.root.geometry("1420x900")
        self.root.minsize(1080, 720)
        self.root.configure(bg=BG)
        self._style()
        self._build()
        self._refresh()
        self.root.protocol("WM_DELETE_WINDOW", self._close)

    def _style(self) -> None:
        style = ttk.Style()
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TNotebook", background=BG, borderwidth=0)
        style.configure("TNotebook.Tab", background=PANEL_ALT, foreground=TEXT,
                        padding=(13, 10), font=("Segoe UI", 10, "bold"))
        style.map("TNotebook.Tab", background=[("selected", BLUE)],
                  foreground=[("selected", "white")])
        style.configure("Treeview", background=PANEL, fieldbackground=PANEL,
                        foreground=TEXT, rowheight=28, borderwidth=0,
                        font=("Segoe UI", 10))
        style.configure("Treeview.Heading", background=PANEL_ALT,
                        foreground=CYAN, font=("Segoe UI", 10, "bold"))
        style.map("Treeview", background=[("selected", BLUE)])

    def _label(self, parent, text, size=10, color=TEXT, bold=False, **kwargs):
        return tk.Label(parent, text=text, bg=kwargs.pop("bg", PANEL), fg=color,
                        font=("Segoe UI", size, "bold" if bold else "normal"),
                        anchor=kwargs.pop("anchor", "w"), **kwargs)

    def _panel(self, parent, title, **kwargs):
        frame = tk.Frame(parent, bg=PANEL, highlightbackground=BLUE,
                         highlightthickness=1, padx=12, pady=10, **kwargs)
        self._label(frame, title, 12, CYAN, True).pack(anchor="w", pady=(0, 9))
        return frame

    def _button(self, parent, text, command, color=BLUE, fg="white"):
        return tk.Button(parent, text=text, command=command, bg=color, fg=fg,
                         activebackground=CYAN, activeforeground=BG,
                         relief="flat", bd=0, padx=13, pady=8,
                         font=("Segoe UI", 10, "bold"), cursor="hand2")

    def _build(self) -> None:
        header = tk.Frame(self.root, bg=BG, padx=18, pady=12)
        header.pack(fill="x")
        self._label(header, "◈  AI WORKSTATION", 20, CYAN, True, bg=BG).pack(side="left")
        self._label(header, "BUILD  •  MANAGE  •  SHARE  •  GROW", 10, MUTED,
                    True, bg=BG).pack(side="left", padx=25)
        self._label(header, "FOUNDER CONTROL  |  MANUAL LAUNCH ONLY", 9,
                    GREEN, True, bg=BG).pack(side="right")

        controls = tk.Frame(self.root, bg=BG, padx=18, pady=0)
        controls.pack(fill="x", pady=(0, 10))
        self.start_button = self._button(controls, "▶  START", self._start, "#087f50")
        self.pause_button = self._button(controls, "Ⅱ  PAUSE", self._pause, "#075f9d")
        self.resume_button = self._button(controls, "▶  RESUME", self._resume, "#087f50")
        self.stop_button = self._button(controls, "■  STOP", self._stop, "#8b2943")
        for button in (self.start_button, self.pause_button, self.resume_button, self.stop_button):
            button.pack(side="left", padx=(0, 8))
        self.state_label = self._label(controls, "● STOPPED — MANUAL START REQUIRED",
                                       10, YELLOW, True, bg=BG)
        self.state_label.pack(side="right", pady=8)

        self.notebook = ttk.Notebook(self.root)
        self.notebook.pack(fill="both", expand=True, padx=14, pady=(0, 10))
        self.pages = {}
        for name in self.NAV:
            page = tk.Frame(self.notebook, bg=BG, padx=12, pady=12)
            self.notebook.add(page, text=name)
            self.pages[name] = page
        self._build_dashboard(self.pages["Work Station"])
        for name in self.NAV[1:]:
            self._build_placeholder(self.pages[name], name)

        footer = tk.Frame(self.root, bg="#03101e", padx=16, pady=8)
        footer.pack(fill="x", side="bottom")
        self.footer_label = self._label(
            footer, "●  AI WORKSTATION  |  Text AI available when API key is configured; no agents connected",
            9, GREEN, True, bg="#03101e")
        self.footer_label.pack(side="left")
        self._label(footer, "Permissions: DENY BY DEFAULT", 9, MUTED,
                    True, bg="#03101e").pack(side="right")

    def _build_dashboard(self, page) -> None:
        page.columnconfigure(0, weight=1, minsize=205)
        page.columnconfigure(1, weight=4, minsize=420)
        page.columnconfigure(2, weight=1, minsize=220)
        page.rowconfigure(0, weight=1)

        left = tk.Frame(page, bg=BG)
        left.grid(row=0, column=0, sticky="nsew", padx=(0, 8))
        overview = self._panel(left, "▣  SYSTEM OVERVIEW")
        overview.pack(fill="x", pady=(0, 9))
        for line in ("CPU usage: Not monitored", "Memory: Not monitored",
                     "GPU: Not monitored", "Disk: Not monitored",
                     "Network: Not connected", "Internet: Not checked",
                     "Status: Local demo shell"):
            self._label(overview, line, 9, MUTED).pack(anchor="w", pady=3)

        activity = self._panel(left, "▤  RECENT ACTIVITY")
        activity.pack(fill="x", pady=(0, 9))
        self.activity_text = tk.Text(activity, height=12, bg=PANEL, fg=TEXT,
                                     insertbackground=TEXT, relief="flat",
                                     wrap="word", font=("Segoe UI", 9))
        self.activity_text.pack(fill="both", expand=True)
        self.activity_text.insert("end", "Workstation launched manually.\n")
        self.activity_text.insert("end", "Session starts in Stopped state.\n")
        self.activity_text.insert("end", "No background tasks are running.\n")
        self.activity_text.configure(state="disabled")

        tasks = self._panel(left, "▤  LOCAL TASK QUEUE")
        tasks.pack(fill="both", expand=True)
        task_add = tk.Frame(tasks, bg=PANEL)
        task_add.pack(fill="x", pady=(0, 7))
        self.task_entry = tk.Entry(task_add, bg="#102b49", fg=TEXT,
                                   insertbackground=TEXT, relief="flat",
                                   font=("Segoe UI", 9))
        self.task_entry.pack(side="left", fill="x", expand=True, ipady=6)
        self.task_entry.bind("<Return>", lambda _event: self._add_task())
        self._button(task_add, "+", self._add_task).pack(side="right", padx=(5, 0))
        self.task_tree = ttk.Treeview(tasks, columns=("status",), show="tree headings",
                                      height=5)
        self.task_tree.heading("#0", text="Task")
        self.task_tree.heading("status", text="State")
        self.task_tree.column("#0", width=145, stretch=True)
        self.task_tree.column("status", width=65, anchor="center", stretch=False)
        self.task_tree.pack(fill="both", expand=True)

        center = tk.Frame(page, bg=BG)
        center.grid(row=0, column=1, sticky="nsew", padx=4)
        hero = tk.Frame(center, bg="#092b50", highlightbackground=CYAN,
                        highlightthickness=1, padx=18, pady=16)
        hero.pack(fill="x", pady=(0, 10))
        self._label(hero, "AI WORKSTATION", 25, CYAN, True, bg="#092b50").pack(anchor="center")
        self._label(hero, "Your personal AI-powered computing platform", 11,
                    TEXT, bg="#092b50").pack(anchor="center", pady=(3, 0))
        self._label(hero, "Build  •  Manage  •  Share  •  Grow", 10,
                    CYAN, True, bg="#092b50").pack(anchor="center", pady=(5, 0))

        chat = self._panel(center, "▣  COMMAND AI CHAT")
        chat.pack(fill="both", expand=True)
        import os
        api_ready = bool(os.environ.get("OPENAI_API_KEY"))
        self.chat_status = self._label(chat, "OPENAI COMMAND AI — READY" if api_ready else "API KEY NOT DETECTED — RESTART AFTER CONFIGURING", 8, GREEN if api_ready else YELLOW, True)
        self.chat_status.pack(anchor="w")
        self.chat_history = tk.Text(chat, bg="#07182b", fg=TEXT,
                                    insertbackground=TEXT, relief="flat",
                                    wrap="word", font=("Segoe UI", 10),
                                    padx=10, pady=10, height=12)
        self.chat_history.pack(fill="both", expand=True, pady=8)
        self.chat_history.configure(state="disabled")
        self._load_chat_history()
        compose = tk.Frame(chat, bg=PANEL)
        compose.pack(fill="x")
        self.chat_entry = tk.Entry(compose, bg="#102b49", fg=TEXT,
                                   insertbackground=TEXT, relief="flat",
                                   font=("Segoe UI", 10))
        self.chat_entry.pack(side="left", fill="x", expand=True, ipady=10, padx=(0, 8))
        self.chat_entry.bind("<Return>", lambda _event: self._send_chat())
        self.send_button = self._button(compose, "SEND", self._send_chat)
        self.send_button.pack(side="right")
        self.chat_busy = False

        right = tk.Frame(page, bg=BG)
        right.grid(row=0, column=2, sticky="nsew", padx=(8, 0))
        agents = self._panel(right, "◉  AI AGENTS STATUS")
        agents.pack(fill="x", pady=(0, 9))
        for name, status in (("Command AI", "Not connected"),
                             ("Builder AI", "Standby"),
                             ("Verifier AI", "Standby"),
                             ("Correction AI", "Standby"),
                             ("Approval AI", "Standby"),
                             ("Safety AI", "Local rules only")):
            row = tk.Frame(agents, bg=PANEL)
            row.pack(fill="x", pady=3)
            self._label(row, "●  " + name, 9, CYAN).pack(side="left")
            self._label(row, status, 8, MUTED).pack(side="right")

        projects = self._panel(right, "▰  PROJECT STATUS")
        projects.pack(fill="x", pady=(0, 9))
        self._label(projects, "AI Workstation desktop foundation", 9, TEXT,
                    wraplength=190, justify="left").pack(anchor="w")
        self._label(projects, "Progress: interface foundation", 8, MUTED).pack(anchor="w", pady=5)
        self._label(projects, "No live project telemetry connected.", 8,
                    MUTED, wraplength=190, justify="left").pack(anchor="w")

        permissions = self._panel(right, "⬡  PERMISSIONS")
        permissions.pack(fill="both", expand=True)
        self._label(permissions, "DENY BY DEFAULT", 8, GREEN, True).pack(anchor="w")
        for item in ("Files / folders — Not granted",
                     "Software execution — Not granted",
                     "Hardware access — Not granted",
                     "Network access — Not granted",
                     "Remote access — Not granted",
                     "SDR transmit — Disabled"):
            self._label(permissions, "○  " + item, 8, MUTED,
                        wraplength=190, justify="left").pack(anchor="w", pady=4)

    def _build_placeholder(self, page, name: str) -> None:
        page.columnconfigure(0, weight=1)
        page.rowconfigure(1, weight=1)
        heading = tk.Frame(page, bg="#092b50", highlightbackground=CYAN,
                           highlightthickness=1, padx=18, pady=16)
        heading.grid(row=0, column=0, sticky="ew", pady=(0, 12))
        self._label(heading, name.upper(), 20, CYAN, True, bg="#092b50").pack(anchor="w")
        body = self._panel(page, "MODULE STATUS")
        body.grid(row=1, column=0, sticky="nsew")
        descriptions = {
            "AI Agents": "Agent registry and orchestration are not implemented. No AI agents are connected.",
            "Network Core": "Peer networking, routing, gateways, and offline messaging are not implemented.",
            "Resource Sharing": "No files, storage, CPU, GPU, or internet gateway resources are being shared.",
            "Hardware Control": "Hardware monitoring and device control are not connected. No device permissions are granted.",
            "Security & Permissions": "All powerful permissions are denied by default. No remote access or software execution is enabled.",
            "Settings": "Local desktop settings. Provider credentials and external integrations have not been configured.",
            "About": "AI Workstation is a Windows-hosted distributed platform project. This build is a local UI foundation, not a connected multi-agent system.",
        }
        self._label(body, descriptions.get(name, "Module not yet implemented."),
                    12, TEXT, wraplength=900, justify="left").pack(anchor="w", pady=(4, 16))
        self._label(body, "CURRENT STATE: NOT CONNECTED / NOT IMPLEMENTED",
                    10, YELLOW, True).pack(anchor="w")
        if name == "Security & Permissions":
            for permission in ("File and folder access", "Software execution",
                               "Hardware control", "Network access",
                               "Remote access", "Radio transmission"):
                self._label(body, "○  " + permission + " — DENIED",
                            10, MUTED).pack(anchor="w", pady=5)
        elif name == "AI Agents":
            for agent in ("Command AI", "Builder AI", "Verifier AI",
                          "Correction AI", "Approval AI", "Safety AI"):
                self._label(body, "●  " + agent + " — Not connected",
                            10, MUTED).pack(anchor="w", pady=5)

    def _refresh(self) -> None:
        self.state_label.configure(
            text=f"●  {self.state.upper()}" +
                 (" — MANUAL START REQUIRED" if self.state == "Stopped" else ""))
        self.start_button.configure(state="normal" if self.state == "Stopped" else "disabled")
        self.pause_button.configure(state="normal" if self.state == "Running" else "disabled")
        self.resume_button.configure(state="normal" if self.state == "Paused" else "disabled")
        self.stop_button.configure(state="normal" if self.state != "Stopped" else "disabled")
        for item in self.task_tree.get_children() if hasattr(self, "task_tree") else ():
            self.task_tree.delete(item)
        if hasattr(self, "task_tree"):
            for task in self.store.list_tasks():
                self.task_tree.insert("", "end", text=task["title"],
                                      values=(task["status"],))

    def _set_state(self, state: str) -> None:
        self.state = state
        self.store.set_state(state)
        self._refresh()

    def _start(self) -> None:
        self._set_state("Running")

    def _pause(self) -> None:
        if self.state == "Running":
            self._set_state("Paused")

    def _resume(self) -> None:
        if self.state == "Paused":
            self._set_state("Running")

    def _stop(self) -> None:
        self._set_state("Stopped")

    def _load_chat_history(self) -> None:
        messages = self.store.list_chat_messages(limit=100)
        if not messages:
            self._append_chat_text("COMMAND AI\nReady to help. Send a message to begin.\n\n")
            return
        for item in messages:
            label = "YOU" if item["role"] == "user" else "COMMAND AI"
            self._append_chat_text(label + "\n" + item["content"] + "\n\n")

    def _append_chat_text(self, content: str) -> None:
        self.chat_history.configure(state="normal")
        self.chat_history.insert("end", content)
        self.chat_history.see("end")
        self.chat_history.configure(state="disabled")

    def _send_chat(self) -> None:
        if self.chat_busy:
            return
        message = self.chat_entry.get().strip()
        if not message:
            return
        self.chat_entry.delete(0, "end")
        self.store.add_chat_message("user", message)
        self._append_chat_text("YOU\n" + message + "\n\nCOMMAND AI\nThinking...\n\n")
        self.chat_busy = True
        self.send_button.configure(state="disabled")
        self.chat_status.configure(text="CONNECTING TO OPENAI — " + DEFAULT_MODEL, fg=CYAN)
        threading.Thread(target=self._request_chat_reply, daemon=True).start()

    def _request_chat_reply(self) -> None:
        try:
            history = self.store.list_chat_messages(limit=30)
            reply = ask_command_ai(history)
            self.store.add_chat_message("assistant", reply)
            self.root.after(0, self._chat_reply_ready, reply, None)
        except CommandAIError as exc:
            self.root.after(0, self._chat_reply_ready, None, str(exc))
        except Exception as exc:
            self.root.after(0, self._chat_reply_ready, None, "Unexpected error: " + str(exc))

    def _chat_reply_ready(self, reply: str | None, error: str | None) -> None:
        self.chat_busy = False
        self.send_button.configure(state="normal")
        if error:
            self.chat_status.configure(text="AI REQUEST FAILED — CHECK API / CONNECTION", fg=YELLOW)
            self._append_chat_text("COMMAND AI ERROR\n" + error + "\n\n")
        else:
            self.chat_status.configure(text="OPENAI CONNECTED — " + DEFAULT_MODEL, fg=GREEN)
            self._append_chat_text("COMMAND AI\n" + str(reply) + "\n\n")
    def _add_task(self) -> None:
        title = self.task_entry.get().strip()
        if not title:
            messagebox.showinfo("Add task", "Enter a task description first.")
            return
        self.store.add_task(title)
        self.task_entry.delete(0, "end")
        self._refresh()

    def _close(self) -> None:
        # Persist a safe stopped state; reopening never resumes work automatically.
        self.store.set_state("Stopped")
        self.root.destroy()


def main() -> None:
    root = tk.Tk()
    WorkstationApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
