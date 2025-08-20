import tkinter as tk
from datetime import datetime

class UIManager:
    def __init__(self, task_manager):
        self.task_manager = task_manager

        self.window = tk.Tk()
        self.window.title("ToDo リスト")
        self.window.geometry("1200x700")
        self.window.config(padx=30, pady=30)

        # カラム幅の設定
        for i in range(4):
            self.window.grid_columnconfigure(i, weight=1)

        self.build_ui()
        self.window.mainloop()

    def build_ui(self):
        # ヘッダー
        tk.Label(self.window, text="📋 タスク一覧", font=("Arial", 18, "bold")).grid(
            row=0, column=0, columnspan=4, pady=(0, 20), sticky="nsew"
        )

        # カラム見出し
        tk.Label(self.window, text="作成日時", font=("Arial", 12, "bold")).grid(row=1, column=0, padx=5, sticky="nsew")
        tk.Label(self.window, text="タイトル", font=("Arial", 12, "bold")).grid(row=1, column=1, padx=5, sticky="nsew")
        tk.Label(self.window, text="内容", font=("Arial", 12, "bold")).grid(row=1, column=2, padx=5, sticky="nsew")
        tk.Label(self.window, text="操作", font=("Arial", 12, "bold")).grid(row=1, column=3, padx=5, sticky="nsew")

        # タスク表示
        self.display_tasks()

        # 新規追加セクションの見出し
        tk.Label(self.window, text="🆕 新しいタスク", font=("Arial", 16, "bold")).grid(
            row=100, column=0, columnspan=4, pady=(30, 10), sticky="nsew"
        )

        # タイトル・内容ラベル（入力欄の真上）
        tk.Label(self.window, text="タイトル", font=("Arial", 12)).grid(row=101, column=1, padx=5, pady=5, sticky="s")
        tk.Label(self.window, text="内容", font=("Arial", 12)).grid(row=101, column=2, padx=5, pady=5, sticky="s")

        # タイトル・内容入力欄
        self.task_title_entry = tk.Entry(self.window, width=30, font=("Arial", 12))
        self.task_title_entry.grid(row=102, column=1, padx=5, pady=5, sticky="nsew")

        self.task_content_entry = tk.Entry(self.window, width=40, font=("Arial", 12))
        self.task_content_entry.grid(row=102, column=2, padx=5, pady=5, sticky="nsew")

        # 追加ボタン
        tk.Button(self.window, text="追加", font=("Arial", 12), command=self.add_task).grid(
            row=102, column=3, padx=10, pady=5, sticky="w"
        )

    def display_tasks(self):
        # タスク表示部クリア
        for widget in self.window.grid_slaves():
            row = int(widget.grid_info()["row"])
            if 2 <= row < 100:
                widget.destroy()

        current_row = 2
        for task in self.task_manager.tasks:
            if not task.deleted:
                tk.Label(self.window, text=task.time, font=("Arial", 11)).grid(
                    row=current_row, column=0, padx=5, pady=2, sticky="nsew"
                )
                tk.Label(self.window, text=task.title, font=("Arial", 11)).grid(
                    row=current_row, column=1, padx=5, pady=2, sticky="nsew"
                )
                tk.Label(self.window, text=task.content, font=("Arial", 11)).grid(
                    row=current_row, column=2, padx=5, pady=2, sticky="nsew"
                )
                tk.Button(self.window, text="削除", font=("Arial", 11),
                          command=lambda t=task: self.delete_task(t)).grid(
                    row=current_row, column=3, padx=5, pady=2, sticky="nsew"
                )
                current_row += 1

    def add_task(self):
        title = self.task_title_entry.get()
        content = self.task_content_entry.get()
        if title.strip() == "" and content.strip() == "":
            return  # 空欄は無視

        time = datetime.now().strftime("%Y/%m/%d %H:%M:%S")
        new_task_data = {"time": time, "title": title, "content": content}
        self.task_manager.add_task(new_task_data)

        self.task_title_entry.delete(0, tk.END)
        self.task_content_entry.delete(0, tk.END)

        self.display_tasks()

    def delete_task(self, task):
        self.task_manager.delete_task(task)
        self.display_tasks()
