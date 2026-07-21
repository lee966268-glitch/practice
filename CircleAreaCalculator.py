import tkinter as tk
from tkinter import ttk
import math

def calculate():
    try:
        r = float(entry_radius.get())
        if r < 0:
            result_label.config(text="半径不能为负数！", foreground="red")
            return
        area = math.pi * r ** 2
        result_label.config(text=f"面积 = {area:.4f} cm²", foreground="blue")
    except ValueError:
        result_label.config(text="请输入有效的数字！", foreground="red")

# 创建主窗口
root = tk.Tk()
root.title("圆形面积计算器")
root.geometry("400x300")
root.resizable(False, False)

# 标题
title_label = ttk.Label(root, text="圆形面积计算器", font=("微软雅黑", 16, "bold"))
title_label.pack(pady=20)

# 输入框
frame = ttk.Frame(root)
frame.pack(pady=10)

ttk.Label(frame, text="半径 (cm):", font=("微软雅黑", 12)).grid(row=0, column=0, padx=10, pady=10)
entry_radius = ttk.Entry(frame, width=15, font=("微软雅黑", 12))
entry_radius.grid(row=0, column=1, padx=10, pady=10)

# 计算按钮
btn = ttk.Button(root, text="计算面积", command=calculate)
btn.pack(pady=15)

# 结果显示
result_label = ttk.Label(root, text="结果将显示在这里", font=("微软雅黑", 14))
result_label.pack(pady=20)

root.mainloop()