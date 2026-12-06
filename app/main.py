"""Manually launched AI Workstation shell. No agents or providers execute yet."""
from __future__ import annotations

import tkinter as tk
from tkinter import messagebox, ttk

from app.store import Store


class WorkstationApp:
    STATES = ("Stopped", "Running", "Paused")

    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.store = Store()
        self.state = self.store.get_state()
        if self.state not in self.STATES:
            self.state = "Stopped"
            self.store.set_state(self.state)
        self.root.title("AI Workstation")
        self.root.geometry("1000x680")
        self.root.minsize(820, 560)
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
        style.configure("Header.TLabel", font=("Segoe UI", 18, "bold"))
        style.configure("Section.TLabel", font=("Segoe UI", 11, "bold"))
        style.configure("State.TLabel", font=("Segoe UI", 12, "bold"))
        style.configure("Treeview", rowheight=28, font=("Segoe UI", 10))
        style.configure("Treeview.Heading", font=("Segoe UI", 10, "bold"))

    def _build(self) -> None:
        outer = ttk.Frame(self.root, padding=18)
        outer.pack(fill="both", expand=True)
        header = ttk.Frame(outer)
        header.pack(fill="x")
        ttk.Label(header, text="AI Workstation", style="Header.TLabel").pack(side="left")
        ttk.Label(header, text="LOCAL DESKTOP FOUNDATION", foreground="#55718a").pack(side="right", pady=8)

        controls = ttk.LabelFrame(outer, text="Workstation controls", padding=12)
        controls.pack(fill="x", pady=(18, 12))
        self.state_label = ttk.Label(controls, text=f"State: {self.state}", style="State.TLabel")
        self.state_label.pack(side="left", padx=(0, 18))
        self.start_button = ttk.Button(controls, text="Start", command=self._start)
        self.start_button.pack(side="left", padx=4)
        self.pause_button = ttk.Button(controls, text="Pause", command=self._pause)
        self.pause_button.pack(side="left", padx=4)
        self.resume_button = ttk.Button(controls, text="Resume", command=self._resume)
        self.resume_button.pack(side="left", padx=4)
        self.stop_button = ttk.Button(controls, text="Stop", command=self._stop)
        self.stop_button.pack(side="left", padx=4)

        content = ttk.Panedwindow(outer, orient="horizontal")
        content.pack(fill="both", expand=True, pady=8)
        task_panel = ttk.LabelFrame(content, text="Tasks", padding=12)
        agent_panel = ttk.LabelFrame(content, text="Agent activity", padding=12)
        content.add(task_panel, weight=3)
        content.add(agent_panel, weight=2)

        add_row = ttk.Frame(task_panel)
        add_row.pack(fill="x", pady=(0, 10))
        self.task_entry = ttk.Entry(add_row)
        self.task_entry.pack(side="left", fill="x", expand=True)
        self.task_entry.bind("<Return>", lambda _event: self._add_task())
        ttk.Button(add_row, text="Add task", command=self._add_task).pack(side="left", padx=(8, 0))
        self.task_tree = ttk.Treeview(task_panel, columns=("status", "created"), show="tree headings")
        self.task_tree.heading("#0", text="Task")
        self.task_tree.heading("status", text="Status")
        self.task_tree.heading("created", text="Created")
        self.task_tree.column("#0", width=280)
        self.task_tree.column("status", width=90, anchor="center")
        self.task_tree.column("created", width=145, anchor="center")
        self.task_tree.pack(fill="both", expand=True)

        ttk.Label(agent_panel, text="No agents connected", style="Section.TLabel").pack(anchor="w")
        ttk.Label(agent_panel, text=("The agent system is not implemented yet. This panel will "
                 "show assigned work, live progress, verification, and correction activity "
                 "when agent adapters are added."), wraplength=260, justify="left").pack(anchor="w", pady=(8, 18))
        ttk.Separator(agent_panel).pack(fill="x", pady=8)
        ttk.Label(agent_panel, text="Safety status", style="Section.TLabel").pack(anchor="w")
        ttk.Label(agent_panel, text="No file, drive, network, hardware, or software permissions are enabled.",
                  wraplength=260, justify="left").pack(anchor="w", pady=(8, 0))

        footer = ttk.Label(outer, text="Manual launch only • Tasks are saved locally • Nothing executes automatically",
                           foreground="#55718a")
        footer.pack(anchor="w", pady=(12, 0))

    def _refresh(self) -> None:
        self.state_label.configure(text=f"State: {self.state}")
        self.start_button.configure(state="normal" if self.state == "Stopped" else "disabled")
        self.pause_button.configure(state="normal" if self.state == "Running" else "disabled")
        self.resume_button.configure(state="normal" if self.state == "Paused" else "disabled")
        self.stop_button.configure(state="normal" if self.state != "Stopped" else "disabled")
        for item in self.task_tree.get_children():
            self.task_tree.delete(item)
        for task in self.store.list_tasks():
            self.task_tree.insert("", "end", text=task["title"],
                                  values=(task["status"], task["created_at"]))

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
