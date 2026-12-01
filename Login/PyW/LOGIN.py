# SPDX-License-Identifier: GPL-3.0-or-later
"""WacOS welcome screen. Authentication is handled by the host OS."""
import datetime
import os
import shutil
import subprocess
import sys
import tkinter as tk
from tkinter import filedialog

def lock_command(platform, session_id=None, which=shutil.which):
    if platform == "win32":
        return ["rundll32.exe", "user32.dll,LockWorkStation"]
    if platform == "darwin":
        return ["/usr/bin/pmset", "displaysleepnow"]
    if platform.startswith("linux") and session_id and which("loginctl"):
        return ["loginctl", "lock-session", session_id]
    return None

def main():
    root = tk.Tk()
    root.title("WacOS • Welcome preview")
    root.geometry("1100x700")
    root.configure(bg="#14283c")
    canvas = tk.Canvas(root, highlightthickness=0, bg="#14283c")
    canvas.pack(fill="both", expand=True)
    wallpaper = None
    full = False
    def render(event=None):
        w, h = canvas.winfo_width(), canvas.winfo_height()
        canvas.delete("all")
        for i in range(80):
            f = i / 79
            color = "#%02x%02x%02x" % (int(17+35*f), int(35+65*f), int(65+55*f))
            canvas.create_rectangle(0, h*i/80, w, h*(i+1)/80+1, fill=color, outline="")
        if wallpaper:
            canvas.create_image(w/2, h/2, image=wallpaper)
        now = datetime.datetime.now()
        canvas.create_text(w/2,h*.16,text=now.strftime("%A, %B %d"),fill="white",font=("Helvetica",22))
        canvas.create_text(w/2,h*.29,text=now.strftime("%H:%M"),fill="white",font=("Helvetica",min(108,max(40,w//11)),"bold"))
        canvas.create_oval(w/2-35,h*.64-35,w/2+35,h*.64+35,fill="#35566e",outline="#d0e5ef",width=2)
        canvas.create_text(w/2,h*.64,text="W",fill="white",font=("Helvetica",30,"bold"))
        canvas.create_text(w/2,h*.74,text="Welcome to WacOS",fill="white",font=("Helvetica",20,"bold"))
        canvas.create_text(w/2,h*.80,text="Preview • use native system authentication to secure your session",fill="white",font=("Helvetica",11),width=max(100,w-30))
    def tick():
        render()
        root.after(1000,tick)
    def toggle(event=None):
        nonlocal full
        full = not full
        root.attributes("-fullscreen",full)
    def choose():
        nonlocal wallpaper
        path = filedialog.askopenfilename(filetypes=[("PNG / GIF", "*.png *.gif")])
        if path:
            try:
                wallpaper = tk.PhotoImage(file=path)
                render()
            except tk.TclError:
                status.set("Unable to open wallpaper.")
    def secure():
        cmd = lock_command(sys.platform,os.environ.get("XDG_SESSION_ID"))
        if not cmd or sys.platform == "darwin":
            status.set("Use your system's native lock shortcut.")
            return
        try:
            subprocess.run(cmd,check=True,timeout=5)
            status.set("Lock requested; authentication is managed by your OS.")
        except (OSError,subprocess.SubprocessError):
            status.set("Lock request failed. Use your native lock shortcut.")
    bar = tk.Frame(root,bg="#14283c")
    bar.pack(fill="x")
    for label,action in [("Lock device",secure),("Wallpaper",choose),("Fullscreen",toggle),("Exit preview",root.destroy)]:
        tk.Button(bar,text=label,command=action,padx=12,pady=6).pack(side="left",padx=4,pady=8)
    status = tk.StringVar(value="F11: fullscreen • Esc: exit fullscreen")
    tk.Label(root,textvariable=status,bg="#14283c",fg="white").pack(fill="x")
    root.bind("<F11>",toggle)
    def escape(event):
        if full:
            toggle()
    root.bind("<Escape>",escape)
    canvas.bind("<Configure>",render)
    tick()
    root.mainloop()

if __name__ == "__main__":
    main()
