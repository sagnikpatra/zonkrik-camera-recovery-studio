"""Read-only history of local recovery reports."""
import csv
import json
import os
import shutil
import tkinter as tk
from pathlib import Path
from tkinter import ttk, filedialog, messagebox

FIELDS = ("Folder", "Status", "Validated", "Partial", "Failed", "Missing", "Bad sectors")
COUNTS = ("validated_count", "partial_count", "failed_count", "missing_recordings", "unreadable_sectors")


def history(root, log):
    rows = []
    for folder in sorted(root.iterdir(), reverse=True):
        if not folder.is_dir() or folder.is_symlink() or folder.is_junction():
            continue
        path = folder / "recovery_report.json"
        try:
            if path.stat().st_size > 64 * 1024**2:
                raise ValueError("Report exceeds 64 MiB")
            report = json.loads(path.read_text(encoding="utf-8-sig"))
            if not isinstance(report, dict):
                raise ValueError("Invalid report")
            status = report.get("status", "unknown")
            if status == "complete" and report.get("complete") is not True:
                status = "review"
            counts = [report.get(k) for k in COUNTS]
            rows.append((folder.name, str(status), *(n if type(n) is int and n >= 0 else "-" for n in counts)))
        except FileNotFoundError:
            continue
        except (OSError, ValueError, RecursionError) as error:
            log.exception("history_report", error, path=str(path))
            rows.append((folder.name, "unreadable", *["-"] * len(COUNTS)))
    return rows


def select(rows, query, attention):
    return [r for r in rows if (not attention or r[1] != "complete")
            and query.strip().casefold() in " ".join(r[:2]).casefold()]


def export(path, rows):
    with path.open("x", newline="", encoding="utf-8-sig") as stream:
        writer = csv.writer(stream)
        writer.writerow(FIELDS)
        for row in rows:
            writer.writerow(["'" + s if s != "-" and s.lstrip().startswith(("=", "+", "-", "@"))
                             else s for s in map(str, row)])


def add_history(app, base):
    frame = ttk.Frame(app.notebook, padding=16)
    app.notebook.add(frame, text="History / setup")
    info = tk.StringVar()
    query = tk.StringVar()
    attention = tk.BooleanVar()
    rows = []
    root = None
    ttk.Label(frame, textvariable=info, wraplength=800, foreground="#52c8b0").pack(anchor="w")
    ttk.Label(frame, text="Saved report counts • A dash means unreported. Refresh after a job finishes.").pack(anchor="w", pady=8)
    bar = ttk.Frame(frame)
    bar.pack(fill="x")
    ttk.Label(bar, text="Search").pack(side="left")
    ttk.Entry(bar, textvariable=query).pack(side="left", padx=8)
    ttk.Checkbutton(bar, text="Needs attention", variable=attention).pack(side="left")
    bottom = ttk.Frame(frame)
    bottom.pack(side="bottom", fill="x", pady=8)
    table = ttk.Treeview(frame, columns=FIELDS, show="headings", selectmode="browse")
    for column in FIELDS:
        table.heading(column, text=column)
        table.column(column, width=310 if column == "Folder" else 85, minwidth=55)
    scroll = ttk.Scrollbar(frame, command=table.yview)
    table.configure(yscrollcommand=scroll.set)
    scroll.pack(side="right", fill="y")
    table.pack(fill="both", expand=True)

    def filtered():
        return select(rows, query.get(), attention.get())

    def render(*args):
        table.delete(*table.get_children())
        for i, row in enumerate(filtered()):
            table.insert("", "end", iid=str(i), values=row)

    def refresh():
        nonlocal root
        root = Path(app.folder.get())
        rows.clear()
        missing = [name for name in ("ffmpeg.exe", "ffprobe.exe") if not (base / name).is_file()]
        tools = "Missing beside app: " + ", ".join(missing) if missing else "FFmpeg and FFprobe present"
        try:
            if not root.is_absolute():
                raise ValueError("Select an absolute recovery folder on the DVD tab.")
            free = shutil.disk_usage(root if root.exists() else root.anchor).free
            if root.exists():
                rows.extend(history(root, app.app_log))
            info.set(f"{tools}  •  {free / 1024**3:.1f} GiB free  •  {len(rows)} reports\n{root}")
        except (OSError, ValueError) as error:
            app.app_log.exception("history_scan", error)
            info.set(f"{tools}  •  {error}")
        render()

    def open_run(event=None):
        if table.selection():
            folder = root / filtered()[int(table.selection()[0])][0]
            if folder.is_dir() and folder.resolve().parent == root.resolve():
                os.startfile(folder)

    def save():
        path = filedialog.asksaveasfilename(defaultextension=".csv", initialfile="recovery-history.csv")
        if path:
            try:
                export(Path(path), filtered())
            except OSError as error:
                app.app_log.exception("history_export", error)
                messagebox.showerror("Choose a new CSV filename", str(error))

    ttk.Button(bar, text="Refresh / check setup", command=refresh).pack(side="right")
    ttk.Button(bottom, text="Open selected folder", command=open_run).pack(side="left")
    ttk.Button(bottom, text="Export filtered CSV", command=save).pack(side="left", padx=8)
    table.bind("<Double-1>", open_run)
    for var in (query, attention):
        var.trace_add("write", render)
    app.notebook.bind("<<NotebookTabChanged>>",
                      lambda e: refresh() if app.notebook.select() == str(frame) else None, add="+")
