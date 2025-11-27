import tkinter as tk
import sys
import random

text = [
    "想你了",
    "靠近光",
    "爱你哦",
    "晒晒心情",
    "不要灰心",
    "优雅的谢幕",
    "顺其自然",
    "保持热爱",
    "日光倾城",
    "漫山离离花",
    "活在当下",
    "你更值得"
]
background_color = [
    "#85c446",
    "#689550",
    "#c0de9e",
    "#b9dca4"
]
title = "Be happy"
tip_width = 200
tip_height = 80
delay = 100
def creat_random_tip() :
    msg = random.choice(text)
    bgc = random.choice(background_color)

    tip = tk.Toplevel(root)
    tip.title(title)
    tip.configure(bg=bgc)
    tip.attributes('-topmost', True)

    label = tk.Label(tip, text=msg, background=bgc, font=('幼圆', 20))
    label.pack(expand=True)

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    x = random.randint(0,screen_width-tip_width)
    y = random.randint(0,screen_height-tip_height)
    tip.geometry(f'{tip_width}x{tip_height}+{x}+{y}')

root = tk.Tk()
root.geometry('100x50+0+0')
end_button = tk.Button(root,text='按下清屏',command=sys.exit)
end_button.pack()

for i in range(50):
    root.after(i*delay, creat_random_tip)
root.mainloop()