import tkinter as tk
import random
import time


class RandomTipCreator:
    def __init__(self):
        self.text = [
            "Hello!",
            "World!",
            "Welcome!",
            "Good day!",
            "Nice to see you!",
            "Have a great day!",
            "Stay positive!",
            "Keep smiling!",
            "You're awesome!",
            "Make today count!"
        ]
        self.background_color = [
            "#969cc5", "#a0bb53", "#ff9999", "#99ff99",
            "#9999ff", "#ffff99", "#ff99ff", "#99ffff",
            "#ffcc99", "#ccff99"
        ]
        self.title = "Happy Tips"
        self.tip_width = 200
        self.tip_height = 100
        self.tips = []

        # 创建主窗口但不显示
        self.root = tk.Tk()
        self.root.withdraw()  # 隐藏主窗口

    def create_tip(self, delay=0):
        """创建一个随机位置的提示窗口"""
        time.sleep(delay)  # 延迟弹出

        msg = random.choice(self.text)
        bgc = random.choice(self.background_color)
        font_size = random.randint(12, 16)

        # 创建子窗口
        tip = tk.Toplevel(self.root)
        tip.title(self.title)
        tip.configure(bg=bgc)
        tip.attributes('-topmost', True)  # 确保窗口在最前面

        # 获取屏幕尺寸并随机定位
        screen_width = tip.winfo_screenwidth()
        screen_height = tip.winfo_screenheight()
        x = random.randint(0, screen_width - self.tip_width)
        y = random.randint(0, screen_height - self.tip_height)

        # 设置窗口位置和大小
        tip.geometry(f'{self.tip_width}x{self.tip_height}+{x}+{y}')

        # 添加文本标签
        label = tk.Label(tip, text=msg, bg=bgc, font=("Arial", font_size))
        label.pack(expand=True)

        # 添加关闭按钮
        close_btn = tk.Button(tip, text="关闭", command=tip.destroy)
        close_btn.pack(pady=5)

        self.tips.append(tip)
        return tip

    def create_multiple_tips(self, count=10, delay_between=0.3):
        """创建多个提示窗口，带有延迟效果"""
        for i in range(count):
            # 使用after方法实现延迟创建，避免阻塞主线程
            self.root.after(int(i * delay_between * 1000), self.create_tip)

    def run(self):
        """运行应用程序"""
        self.create_multiple_tips(10, 0.5)  # 创建10个窗口，每0.5秒一个
        self.root.mainloop()


# 测试代码
if __name__ == "__main__":
    app = RandomTipCreator()
    app.run()
