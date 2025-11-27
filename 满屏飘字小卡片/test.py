import tkinter as tk
from tkinter import font

# 创建临时窗口获取字体列表
root = tk.Tk()
root.withdraw()  # 隐藏窗口

# 获取所有可用字体并按字母排序
all_fonts = sorted(font.families())

# 打印字体数量
print(f"系统中有 {len(all_fonts)} 种可用字体:\n")

# 打印所有字体名称
for i, font_name in enumerate(all_fonts, 1):
    print(f"{i}. {font_name}")

root.destroy()  # 关闭临时窗口