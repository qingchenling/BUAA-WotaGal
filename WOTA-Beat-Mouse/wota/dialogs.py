"""Native file pickers, confirmation dialogs and Chinese IME-friendly project fields."""

import tkinter as tk
from contextlib import contextmanager
from pathlib import Path
from tkinter import filedialog, messagebox

from .chart import CHARTS, IMAGES, MUSIC, VIDEOS


@contextmanager
def parent():
    window = tk.Tk()
    window.withdraw()
    window.attributes("-topmost", True)
    try:
        yield window
    finally:
        window.destroy()


def file(kind, save=False, default=""):
    patterns = {
        "package": ("ZIP 谱包", (".zip",)),
        "audio": ("音乐文件", MUSIC),
        "background": ("图片或视频", IMAGES + VIDEOS),
        "cover": ("封面图片", IMAGES),
    }
    label, suffixes = patterns[kind]
    with parent() as root:
        kwargs = {"parent": root, "filetypes": [(label, " ".join("*" + ext for ext in suffixes))]}
        if kind == "package":
            kwargs["initialdir"] = str(CHARTS)
        if save:
            name = filedialog.asksaveasfilename(
                title="保存谱包", initialfile=default, defaultextension=".zip", **kwargs
            )
        else:
            name = filedialog.askopenfilename(title="选择" + label, **kwargs)
        return Path(name).resolve() if name else None


def confirm(message):
    with parent() as root:
        return messagebox.askyesno("WOTA BEAT", message, parent=root, default="no")


def fields(title, values, validate):
    with parent() as root:
        root.title("WOTA BEAT   /   " + title)
        root.configure(bg="#101622", padx=28, pady=24)
        root.resizable(False, False)
        result = None
        rows = {}
        for i, (name, label, value) in enumerate(values):
            tk.Label(
                root, text=label, font=("Microsoft YaHei UI", 11), fg="#c1cbdd", bg="#101622", anchor="w"
            ).grid(row=i, column=0, sticky="w", padx=(0, 22), pady=8)
            entry = tk.Entry(
                root,
                font=("Microsoft YaHei UI", 11),
                bg="#1d263a",
                relief="flat",
                width=32,
                fg="white",
                insertbackground="white",
            )
            entry.insert(0, str(value))
            entry.grid(row=i, column=1, ipady=5, sticky="ew")
            rows[name] = entry

        def accept(*_):
            nonlocal result
            try:
                result = validate({name: widget.get().strip() for name, widget in rows.items()})
            except ValueError as err:
                messagebox.showerror("请检查输入", str(err), parent=root)
                return
            root.quit()

        root.bind("<Return>", accept)
        root.bind("<Escape>", lambda _: root.quit())
        root.protocol("WM_DELETE_WINDOW", root.quit)
        tk.Button(
            root,
            text="确定",
            bg="#42f4cd",
            font=("Microsoft YaHei UI", 11, "bold"),
            fg="#09111b",
            relief="flat",
            command=accept,
        ).grid(row=len(values), column=1, pady=(16, 0), sticky="ew")
        root.update_idletasks()
        x = (root.winfo_screenwidth() - root.winfo_reqwidth()) // 2
        y = (root.winfo_screenheight() - root.winfo_reqheight()) // 2
        root.geometry(f"+{x}+{y}")
        root.deiconify()
        first = next(iter(rows.values()))
        first.focus_force()
        first.selection_range(0, "end")
        root.mainloop()
        return result
