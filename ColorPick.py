#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# 🎨 颜色转换工具 - HEX/RGB/HSL互转

import tkinter as tk
from tkinter import ttk, messagebox
import colorsys, re

class App:
    def __init__(self, root):
        root.title("ColorPick - 颜色转换器")
        root.geometry("480x380")
        root.configure(bg="#0d1117")
        style = ttk.Style(); style.theme_use("clam")
        for w in ["TLabel","TButton","TFrame"]:
            style.configure(w, background="#0d1117", foreground="#c9d1d9")
        style.configure("TButton", background="#21262d")
        style.map("TButton", background=[("active","#30363d")])

        ttk.Label(root, text="🎨 ColorPick", font=("",16,"bold")).pack(pady=10)
        f = ttk.Frame(root); f.pack(pady=5)
        ttk.Label(f, text="输入颜色:").pack(side="left")
        self.input_var = tk.StringVar(value="#58a6ff")
        ttk.Entry(f, textvariable=self.input_var, width=20).pack(side="left",padx=5)
        ttk.Button(f, text="转换", command=self.convert).pack(side="left",padx=5)
        self.preview = tk.Canvas(root, width=100, height=50, bg="#58a6ff", highlightthickness=2, highlightbackground="#30363d")
        self.preview.pack(pady=10)
        self.result = tk.Text(root, height=8, bg="#161b22", fg="#c9d1d9", font=("Consolas",11))
        self.result.pack(fill="x",padx=20,pady=10)
        ttk.Label(root, text="支持格式: #RRGGBB, rgb(r,g,b), rgb(r,g,b,a), hsl(h,s%,l%)").pack()
        self.status = ttk.Label(root, text="就绪"); self.status.pack()

    def convert(self):
        text = self.input_var.get().strip()
        r=g=b=0; a=1.0
        try:
            if text.startswith("#"):
                text = text.lstrip("#")
                r,g,b = int(text[0:2],16), int(text[2:4],16), int(text[4:6],16)
                if len(text)>=8: a = int(text[6:8],16)/255
            elif "rgb" in text:
                nums = list(map(float, re.findall(r"[\d.]+", text)))
                r,g,b = int(nums[0]), int(nums[1]), int(nums[2])
                if len(nums)>=4: a = nums[3]
            elif "hsl" in text:
                nums = list(map(float, re.findall(r"[\d.]+", text)))
                h,s,l = nums[0]/360, nums[1]/100, nums[2]/100
                r2,g2,b2 = colorsys.hls_to_rgb(h,l,s)
                r,g,b = int(r2*255), int(g2*255), int(b2*255)
            else:
                messagebox.showerror("错误","无法识别颜色格式"); return
            h,s,l = colorsys.rgb_to_hls(r/255,g/255,b/255)
            self.preview.configure(bg=f"#{r:02x}{g:02x}{b:02x}")
            self.result.delete(1.0,tk.END)
            self.result.insert(1.0, f"HEX: #{r:02x}{g:02x}{b:02x}\nRGB: rgb({r}, {g}, {b})\nRGBA: rgba({r}, {g}, {b}, {a:.2f})\nHSL: hsl({int(h*360)}, {int(s*100)}%, {int(l*100)}%)\n")
            self.status.config(text="已转换")
        except Exception as e:
            messagebox.showerror("错误",str(e))

if __name__ == "__main__":
    root = tk.Tk(); App(root); root.mainloop()
